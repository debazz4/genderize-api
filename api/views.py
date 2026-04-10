"""Views to handle request."""
import requests
from datetime import datetime, timezone

from django.core.cache import cache

from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import ClassifyQuerySerializer
from .throttles import ClassifyAnonThrottle

class ClassifyView(APIView):
    throttle_classes = [ClassifyAnonThrottle]
    
    def get(self, request):
         # Validate input via serializer
        serializer = ClassifyQuerySerializer(data=request.GET)

        if not serializer.is_valid():
            return Response(
                {
                    "status": "error",
                    "message": "Name query parameter is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        name = serializer.validated_data["name"].lower().strip()

        # Check cache first
        cache_key = f"genderize:{name}"
        cached_data = cache.get(cache_key)

        if cached_data:
            cached_data["from_cache"] = True
            return Response(
                {
                    "status": "success",
                    "data": cached_data
                },
                status=status.HTTP_200_OK
            )

        try:
            # Call Genderize API
            url = f"https://api.genderize.io?name={name}"
            res = requests.get(url, timeout=2)

            if res.status_code != 200:
                return Response(
                    {"status": "error", "message": "External API error"},
                    status=status.HTTP_502_BAD_GATEWAY,
                )

            data = res.json()
        
        except requests.RequestException:
            return Response(
                {
                    "status": "error",
                    "message": "External API error"
                },
                status=status.HTTP_502_BAD_GATEWAY
            )

        # Extract values
        gender = data.get("gender")
        probability = data.get("probability")
        count = data.get("count")

        # Edge Case Handling
        if gender is None or count == 0:
            return Response(
                {
                    "status": "error",
                    "message": "No prediction available for the provided name",
                },
                    status=status.HTTP_422_UNPROCESSABLE_ENTITY,
            )

        # Transform data
        sample_size = count
        is_confident = probability >= 0.7 and sample_size >= 100

        processed_at = (
                datetime.now(timezone.utc)
                .isoformat()
                .replace("+00:00", "Z")
            )

        # Build response payload
        response_data = {
            "name": name,
            "gender": gender,
            "probability": probability,
            "sample_size": sample_size,
            "is_confident": is_confident,
            "processed_at": processed_at
        }

        # SAVE TO CACHE (1 hour)
        cache.set(cache_key, response_data, timeout=3600)

        # 8. Return response
        return Response(
            {
                "status": "success",
                "data": response_data
            },
            status=status.HTTP_200_OK
        )