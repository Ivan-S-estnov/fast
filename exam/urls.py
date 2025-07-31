from django.urls import path
from rest_framework.routers import SimpleRouter
from exam.apps import ExamConfig
from exam.views import (
    CourseViewSet,
    LessonListApiView,
    LessonCreateApiView,
    LessonRetrieveApiView,
    LessonUpdateApiView,
    LessonDestroyApiView,
)

app_name = ExamConfig.name

router = SimpleRouter()
router.register("", CourseViewSet)

urlpatterns = [
    path("less/", LessonListApiView.as_view(), name="less_list"),
    path("less/build/", LessonCreateApiView.as_view(), name="less_build"),
    path("less/<int:pk>/", LessonRetrieveApiView.as_view(), name="less_retrieve"),
    path("less/<int:pk>/update/", LessonUpdateApiView.as_view(), name="less_update"),
    path("less/<int:pk>/delete/", LessonDestroyApiView.as_view(), name="less_destroy"),
]
urlpatterns += router.urls
