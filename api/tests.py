"""test cases explored."""
from django.urls import reverse
from rest_framework.test import APITestCase
from unittest.mock import patch

from requests.exceptions import RequestException


class ClassifyAPITest(APITestCase):

    def setUp(self):
        self.url = "/api/classify"

    # Missing name param
    def test_missing_name(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data["status"], "error")

    # Empty name
    def test_empty_name(self):
        response = self.client.get(self.url, {"name": ""})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data["status"], "error")

    # Successful response (mock external API)
    @patch("api.views.requests.get")
    def test_success_response(self, mock_get):

        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {
            "name": "john",
            "gender": "male",
            "probability": 0.99,
            "count": 1234
        }

        response = self.client.get(self.url, {"name": "john"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["status"], "success")

        data = response.data["data"]

        self.assertEqual(data["name"], "john")
        self.assertEqual(data["gender"], "male")
        self.assertEqual(data["sample_size"], 1234)
        self.assertIn("processed_at", data)
        self.assertIn("is_confident", data)

    # No prediction edge case
    @patch("api.views.requests.get")
    def test_no_prediction(self, mock_get):

        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {
            "gender": None,
            "count": 0
        }

        response = self.client.get(self.url, {"name": "unknown"})

        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.data["status"], "error")

    # External API failure
    @patch("api.views.requests.get")
    def test_external_api_failure(self, mock_get):

        mock_get.side_effect = RequestException("API down")

        response = self.client.get(self.url, {"name": "john"})

        self.assertEqual(response.status_code, 502)
        self.assertEqual(response.data["status"], "error")