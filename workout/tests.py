from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from exam.models import Course, Lesson
from workout.models import Checkout
from users.models import User


class CheckoutTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email="test@test.com")
        self.course = Course.objects.create(
            name="test_course",
            description="test_description", owner= self.user
        )
        self.lesson = Lesson.objects.create(name="test_lesson", description="sample_test", course=self.course, owner=self.user)
        self.checkout = Checkout.objects.create(
            lesson=self.lesson,
            question="test_question",
            answer_first="test_answer_first",
            answer_second="test_answer_second",
            answer_third="test_answer_third",
            right_answer="test_right_answer",
            owner= self.user
        )

        self.client.force_authenticate(user=self.user)

    def test_checkout_retrieve(self):
        url = reverse("workout:retrieve", args=(self.checkout.pk,))
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("question"), "test_question")

    def test_checkout_create(self):
        url = reverse("workout:create")
        data = { "lesson": self.lesson,
            "question": "one_question",
            "answer_first": "fully_answer",
            'answer_second': "standard",
            "answer_third": "creative",
            "right_answer": "standard",
            "owner": self.user}
        response = self.client.post(url,data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_check_update(self):
        url = reverse("workout:update", args=(self.checkout.pk,))
        data = {
            "question": "one_question",
            "answer_first": "fully_answer",
            "answer_second": "standard",
            "answer_third": "creative",
            "right_answer": "standard",
        }
        response = self.client.patch(url,data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    def test_checkout_delete(self):
        url = reverse("workout:destroy", args=(self.checkout.pk,))
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_checkout_list(self):
        url = reverse("workout:list")
        response = self.client.get(url)
        print(response.json())
        self.assertEqual(response.status_code, status.HTTP_200_OK)
