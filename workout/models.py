from django.conf import settings
from django.db import models
from exam.models import Lesson


class Checkout(models.Model):
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        verbose_name="Материал теста",
        related_name="lessons",
    )
    question = models.TextField(verbose_name="Вопрос")
    answer_first = models.CharField(max_length=200, verbose_name="Ответ_1", null=False)
    answer_second = models.CharField(max_length=200, verbose_name="Ответ_2", null=False)
    answer_third = models.CharField(max_length=200, verbose_name="Ответ_3", null=True)
    right_answer = models.CharField(
        max_length=200, verbose_name="Правильный ответ", null=False
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        help_text="Укажите владельца теста",
    )

    class Meta:
        verbose_name = "Тест"
        verbose_name_plural = "Тесты"

    def __str__(self):
        return self.question
