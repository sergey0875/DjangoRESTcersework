from django.conf import settings
from django.db import models


class Habit(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    time = models.TimeField()
    action = models.CharField(max_length=255)
    is_pleasant= models.BooleanField()
    related_habit= models.ForeignKey('self',blank=True, null=True, on_delete=models.SET_NULL )
    periodicity = models.PositiveSmallIntegerField(default=1)
    reward = models.CharField(max_length=255, blank=True, null=True)
    duration= models.PositiveSmallIntegerField()
    is_public= models.BooleanField(default=False)
    last_sent_date= models.DateField(null=True, blank=True)
    place = models.CharField(max_length=255)

    def __str__(self):
        return f"Я буду {self.action} в {self.time}"


    class Meta:
        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"





