from django.db import models


class Contact(models.Model):
    first_name = models.CharField(verbose_name='Имя', max_length=100, blank=True, null=True)
    last_name = models.CharField(verbose_name='Фамилия', max_length=100, blank=True, null=True)
    phone = models.CharField(verbose_name='Телефон', max_length=100, blank=True, null=True)
    email = models.EmailField(verbose_name='E-mail', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f'{self.last_name} {self.first_name}'
