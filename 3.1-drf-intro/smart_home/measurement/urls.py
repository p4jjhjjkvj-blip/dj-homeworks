from django.urls import path
from .views import (
    MeasurementCreateAPIView,
    SensorListCreateAPIView,
    SensorRetrieveUpdateAPIView,
)

urlpatterns = [
    path('sensors/', SensorListCreateAPIView.as_view(), name='sensor-list'),
    path('sensors/<int:pk>/', SensorRetrieveUpdateAPIView.as_view(), name='sensor-detail'),
    path('measurements/', MeasurementCreateAPIView.as_view(), name='measurement-create'),
]
