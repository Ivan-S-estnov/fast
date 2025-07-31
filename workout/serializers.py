from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from workout.models import Checkout
from workout.validators import validate_forbidden_words


class CheckoutSerializer(ModelSerializer):
    right_answer = serializers.CharField(validators=[validate_forbidden_words])

    class Meta:
        model = Checkout
        fields = [
            "lesson",
            "question",
            "answer_first",
            "answer_second",
            "answer_third",
            "right_answer",
        ]
