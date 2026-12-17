from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Platform(models.Model):
    name = models.CharField('Название', max_length=100)
    url = models.URLField('Сайт', blank=True)

    class Meta:
        verbose_name = 'платформа'
        verbose_name_plural = 'платформы'

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    platform = models.ForeignKey(Platform, on_delete=models.CASCADE,
                                 related_name='courses', verbose_name='Платформа')

    class Meta:
        verbose_name = 'курс'
        verbose_name_plural = 'курсы'

    def __str__(self):
        return self.title


class Review(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE,
                               related_name='reviews', verbose_name='Курс')
    rating = models.PositiveSmallIntegerField(
        'Оценка', validators=[MinValueValidator(1), MaxValueValidator(5)])
    text = models.TextField('Текст отзыва')
    author_name = models.CharField('Автор', max_length=100)
    created_at = models.DateTimeField('Дата', auto_now_add=True)

    class Meta:
        verbose_name = 'отзыв'
        verbose_name_plural = 'отзывы'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.course}: {self.rating}'
