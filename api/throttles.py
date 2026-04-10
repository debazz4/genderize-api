"""throttles to handle rate limiting."""
from rest_framework.throttling import AnonRateThrottle

class ClassifyAnonThrottle(AnonRateThrottle):
    scope = "anon"

