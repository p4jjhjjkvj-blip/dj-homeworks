from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class AdvertisementAnonRateThrottle(AnonRateThrottle):
    rate = "10/min"


class AdvertisementUserRateThrottle(UserRateThrottle):
    rate = "20/min"
