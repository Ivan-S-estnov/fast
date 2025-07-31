from rest_framework.generics import (
    CreateAPIView,
    ListAPIView,
    UpdateAPIView,
    RetrieveAPIView,
    DestroyAPIView,
)
from rest_framework.permissions import AllowAny

from exam.paginators import CustomPagination
from users.permissions import IsLecturer, IsOwner
from workout.models import Checkout
from workout.serializers import CheckoutSerializer


class CheckoutCreateAPIView(CreateAPIView):
    queryset = Checkout.objects.all()
    serializer_class = CheckoutSerializer
    permission_classes = (IsLecturer, AllowAny)


class CheckoutListAPIView(ListAPIView):
    queryset = Checkout.objects.all()
    serializer_class = CheckoutSerializer
    pagination_class = CustomPagination
    permission_classes = (IsLecturer, AllowAny)


class CheckoutUpdateAPIView(UpdateAPIView):
    queryset = Checkout.objects.all()
    serializer_class = CheckoutSerializer
    permission_classes = (IsLecturer, AllowAny)


class CheckoutRetrieveAPIView(RetrieveAPIView):
    queryset = Checkout.objects.all()
    serializer_class = CheckoutSerializer
    permission_classes = (IsLecturer | IsOwner, AllowAny)


class CheckoutDestroyAPIView(DestroyAPIView):
    queryset = Checkout.objects.all()
    serializer_class = CheckoutSerializer
    permission_classes = (IsLecturer, AllowAny)
