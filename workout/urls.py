from django.urls import path

from workout.apps import WorkoutConfig
from workout.views import (
    CheckoutListAPIView,
    CheckoutRetrieveAPIView,
    CheckoutCreateAPIView,
    CheckoutUpdateAPIView,
    CheckoutDestroyAPIView,
)

app_name = WorkoutConfig.name

urlpatterns = [
    path("test/", CheckoutListAPIView.as_view(), name="list"),
    path("test/<int:pk>/", CheckoutRetrieveAPIView.as_view(), name="retrieve"),
    path("test/create/", CheckoutCreateAPIView.as_view(), name="create"),
    path("test/<int:pk>/update/", CheckoutUpdateAPIView.as_view(), name="update"),
    path("test/<int:pk>/delete/", CheckoutDestroyAPIView.as_view(), name="destroy"),
]
