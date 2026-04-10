"""Serializer to handle input validation."""
from rest_framework import serializers

class ClassifyQuerySerializer(serializers.Serializer):
    name = serializers.CharField(required=True, allow_blank=False)

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Name cannot be empty")
        return value.strip()