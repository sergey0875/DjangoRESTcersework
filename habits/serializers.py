
from rest_framework import serializers

from habits.models import Habit
from habits.validators import (DurationValidator, PeriodicityValidator,
                               PleasantHabitValidator,
                               RelatedHabitIsPleasantValidator,
                               RewardAndRelatedHabitValidator)


class HabitSerializer(serializers.ModelSerializer):
    duration = serializers.IntegerField(validators=[DurationValidator])
    periodicity=serializers.IntegerField(default=1, validators=[PeriodicityValidator])
    related_habit=serializers.PrimaryKeyRelatedField(
        queryset=Habit.objects.all(),
        required=False,
        allow_null=True,
        validators=[RelatedHabitIsPleasantValidator],
    )

    class Meta:
        model = Habit
        fields = "__all__"
        read_only_fields = ("user",)
        validators = [
            RewardAndRelatedHabitValidator,
            PleasantHabitValidator,
        ]

