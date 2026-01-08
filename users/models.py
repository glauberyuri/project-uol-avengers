from django.db import models
from django.core.validators import RegexValidator


class Group(models.TextChoices):
    avengers = 'v', 'Vingadores'
    justice_league = 'jv', 'liga da Justiça'


class User(models.Model):
    name = models.CharField(max_length=180)
    mail = models.CharField(max_length=200, unique=True)
    phone = models.CharField(
        max_length=25,
        null=True,
        blank=True,
        validators=[RegexValidator(
            regex=r'^\(?\d{2}\)?\s?\d{4,5}-?\d{4}$',
            message='Número inválido. Use formato (99) 99999-9999'
        )],
        help_text='Use o formato (99) 99999-9999'
    )
    nickname = models.CharField(max_length=255, unique=True)
    group = models.CharField(
        max_length=255,
        choices=Group.choices,
        default=Group.justice_league,
        help_text='Escolha seu grupo'
    )
