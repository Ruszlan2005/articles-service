# CourseReview — сайт отзывов о курсах (вариант 18)

Запуск:

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py seed              # тестовые данные
    python manage.py createsuperuser   # для админки /admin/
    python manage.py runserver

Страницы: `/` — список курсов, `/course/<id>/` — курс и отзывы, `/recommended/` — курсы с оценкой выше 4,5.
