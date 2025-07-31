from rest_framework.exceptions import ValidationError
from rest_framework.generics import (
    CreateAPIView,
    DestroyAPIView,
    ListAPIView,
    RetrieveAPIView,
    UpdateAPIView,
)
from rest_framework.permissions import IsAuthenticated, AllowAny
from exam.paginators import CustomPagination
from rest_framework.viewsets import ModelViewSet
from users.permissions import IsLecturer, IsOwner
from exam.models import Course, Lesson
from exam.serializers import CourseSerializer, LessonSerializer


class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    pagination_class = CustomPagination

    def perform_create(self, serializer):
        course = serializer.save()
        course.owner = self.request.user
        course.save()

    def get_permissions(self):
        if self.action == ["create", "retrieve", "update", "destroy"]:
            self.permission_classes = (IsLecturer, IsAuthenticated)
        return super().get_permissions()

    serializer_class = CourseSerializer


class LessonCreateApiView(CreateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

    def perform_create(self, serializer):
        lesson = serializer.save()
        courses_object_list = list(Course.objects.filter(owner=self.request.user))
        courses_list = []
        for course in courses_object_list:
            courses_list.append(course.id)
        if lesson.course.id not in courses_list:
            raise ValidationError(
                f"Вы не являетесь владельцем курса {lesson.course.name}!"
            )
        lesson.save()

    permission_classes = [IsOwner, IsAuthenticated]


class LessonListApiView(ListAPIView):
    def get_queryset(self):
        if IsLecturer().has_permission(self.request, self):
            return Lesson.objects.all()
        else:
            return Lesson.objects.filter(owner=self.request.user)

    serializer_class = LessonSerializer
    pagination_class = CustomPagination


class LessonRetrieveApiView(RetrieveAPIView):
    def get_queryset(self):
        if IsLecturer().has_permission(self.request, self):
            return Lesson.objects.all()
        else:
            return Lesson.objects.filter(owner=self.request.user)

    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsLecturer | IsOwner]


class LessonUpdateApiView(UpdateAPIView):
    def get_queryset(self):
        if IsLecturer().has_permission(self.request, self):
            return Lesson.objects.all()
        else:
            return Lesson.objects.filter(owner=self.request.user)

    def perform_update(self, serializer):
        lesson = serializer.save()
        courses_object_list = list(Course.objects.filter(owner=self.request.user))
        courses_list = []
        for course in courses_object_list:
            courses_list.append(course.id)
        if lesson.course.id not in courses_list:
            raise ValidationError(
                f"Вы не являетесь владельцем курса {lesson.course.name}!"
            )
        lesson.save()

    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsLecturer | IsOwner]


class LessonDestroyApiView(DestroyAPIView):
    def get_queryset(self):
        if IsLecturer().has_permission(self.request, self):
            return Lesson.objects.all()
        else:
            return Lesson.objects.filter(owner=self.request.user)

    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsOwner | ~IsLecturer]
