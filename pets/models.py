from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Pet(models.Model):
    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="pet",
    )
    name = models.CharField("Имя", max_length=50, default="Мурка")
    hour = models.PositiveSmallIntegerField(
        "Час дня",
        default=8,
        validators=[MinValueValidator(0), MaxValueValidator(23)],
    )
    sleep = models.PositiveSmallIntegerField(
        "Сон",
        default=70,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    food = models.PositiveSmallIntegerField(
        "Еда",
        default=70,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    social = models.PositiveSmallIntegerField(
        "Общение",
        default=70,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )

    class Meta:
        verbose_name = "Питомец"
        verbose_name_plural = "Питомцы"

    def __str__(self):
        return f"{self.name} ({self.owner.username})"

    @property
    def time_label(self):
        return f"{self.hour:02d}:00"

    @property
    def period(self):
        if 6 <= self.hour < 12:
            return "утро"
        if 12 <= self.hour < 18:
            return "день"
        if 18 <= self.hour < 22:
            return "вечер"
        return "ночь"

    @staticmethod
    def _clamp(value):
        return max(0, min(100, value))

    def advance_hour(self, *, allow_sleep_gain=True):
        """Сдвигает время на 1 час и пересчитывает показатели на бэкенде."""
        self.hour = (self.hour + 1) % 24

        if self.period == "ночь":
            if allow_sleep_gain:
                self.sleep = self._clamp(self.sleep + 12)
            self.food = self._clamp(self.food - 4)
            self.social = self._clamp(self.social - 6)
        elif self.period == "утро":
            self.sleep = self._clamp(self.sleep - 3)
            self.food = self._clamp(self.food - 8)
            self.social = self._clamp(self.social - 4)
        elif self.period == "день":
            self.sleep = self._clamp(self.sleep - 6)
            self.food = self._clamp(self.food - 10)
            self.social = self._clamp(self.social - 5)
        else:  # вечер
            self.sleep = self._clamp(self.sleep - 4)
            self.food = self._clamp(self.food - 7)
            self.social = self._clamp(self.social - 3)

        self.save()

    def feed(self):
        """Покормить: еда растёт, затем проходит 1 час (ночью сон не растёт)."""
        self.food = self._clamp(self.food + 15)
        self.sleep = self._clamp(self.sleep - 2)
        self.advance_hour(allow_sleep_gain=False)

    def talk(self):
        """Пообщаться: общение растёт, затем проходит 1 час (ночью сон не растёт)."""
        self.social = self._clamp(self.social + 15)
        self.food = self._clamp(self.food - 3)
        self.advance_hour(allow_sleep_gain=False)
