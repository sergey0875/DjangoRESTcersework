from rest_framework.exceptions import ValidationError


def RewardAndRelatedHabitValidator(attrs):
    """проверяет словарь attrs"""
    if attrs.get('reward') and attrs.get('related_habit'):
        raise ValidationError(
            "Нельзя одновременно указывать вознаграждение и связанную привычку."
        )
    return attrs


def DurationValidator(duration):
    """Проверяет поле duration, время выполнения должно быть больше 0 и не больше 120 секунд"""

    if duration <= 0 or duration > 120:
        raise ValidationError('Время выполнения должно быть больше 0 и не больше 120 секунд')
    return duration


def RelatedHabitIsPleasantValidator(related_habit):
    """Проверяет, что связанная привычка является приятной."""

    if related_habit and not related_habit.is_pleasant:
        raise ValidationError('В связанные привычки могут попадать только привычки с признаком приятной привычки.')
    return related_habit



def PleasantHabitValidator(attrs):
    """Проверяет, что у приятной привычки нет вознаграждения или связанной привычки."""
    if attrs.get('is_pleasant'):
        if attrs.get('reward') or attrs.get('related_habit'):
            raise ValidationError(
                "У приятной привычки не может быть вознаграждения или связанной привычки."
            )
    return attrs


def PeriodicityValidator(periodicity):
    """Проверяет, что периодичность находится в диапазоне от 1 до 7 дней включительно."""

    if not 1<= periodicity <=7:
        raise ValidationError("Периодичность выполнения привычки должна быть от 1 до 7 дней.")
    return periodicity
