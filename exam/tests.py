from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from exam.models import Course, Lesson
from users.models import User


class CourseTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email="test@test.com")
        self.course = Course.objects.create(
            name="test_course", description="test_description", owner=self.user
        )
        self.lesson = Lesson.objects.create(
            name="test_lesson",
            description="example_check",
            course=self.course,
            owner=self.user,
        )

        self.client.force_authenticate(user=self.user)

    def test_course_retrieve(self):
        url = reverse("exam:course-detail", args=(self.course.pk,))
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("name"), "test_course")

    def test_course_create(self):
        url = reverse("exam:course-list")
        data = {"name": "Курс1"}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_course_update(self):
        url = reverse("exam:course-detail", args=(self.course.pk,))
        data = {"description": "курс тестирования для самообучения"}
        response = self.client.patch(url, data)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("description"), "курс тестирования для самообучения")

    def test_course_delete(self):
        url = reverse("exam:course-detail", args=(self.course.pk,))
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Course.objects.all().count(), 0)

    def test_course_list(self):
        url = reverse("exam:course-list")
        response = self.client.get(url)
        data = response.json()
        result = {
            "count": 1,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": self.course.id,
                    "name": self.course.name,
                    "description": self.course.description,
                    "owner": 1,
                }
            ],
        }
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data, result)


class LessonsTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email="test@test.com")
        self.course = Course.objects.create(
            name="test_course", description="test_description", owner=self.user
        )
        self.lesson = Lesson.objects.create(
            name="test_lesson",
            description="test_lesson_description",
            course=self.course,
            owner=self.user,
        )

        self.client.force_authenticate(user=self.user)

    def test_lesson_retrieve(self):
        url = reverse("exam:less_retrieve", args=(self.lesson.pk,))
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("name"), "test_lesson")

    def test_lesson_create(self):

        url = reverse("exam:less_build")
        data = {
            "name": "Sample_try",
            "description": "fast_lesson",
            "course": self.course,
            "owner": self.user,
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_lesson_update(self):
        url = reverse("exam:less_update", args=(self.lesson.pk,))
        data = {"name": "Урок3"}
        response = self.client.patch(url, data)
        data = response.json()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("name"), "Урок3")

    def test_lesson_delete(self):
        url = reverse("exam:less_destroy", args=(self.lesson.pk,))
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Lesson.objects.all().count(), 0)

    def test_lesson_list(self):
        url = reverse("exam:less_list")
        response = self.client.get(url)
        data = response.json()
        result_lesson = {
            "count": 1,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": self.lesson.id,
                    "course": {
                        "id": self.course.id,
                        "name": self.course.name,
                        "description": self.course.description,
                        "owner": 1,
                    },
                    "name": self.lesson.name,
                    "description": self.lesson.description,
                    "owner": 1,
                }
            ],
        }

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data, result_lesson)
