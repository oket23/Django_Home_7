from django.db import models

class Restaurant(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва")
    specialization = models.CharField(max_length=150, verbose_name="Спеціалізація")
    address = models.CharField(max_length=250, verbose_name="Адреса")
    website = models.URLField(blank=True, null=True, verbose_name="Вебсайт")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")

    class Meta:
        verbose_name = "Ресторан"
        verbose_name_plural = "Ресторани"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.specialization})"