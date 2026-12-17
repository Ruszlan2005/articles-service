from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ReviewForm
from .models import Course


def courses_with_rating():
    return (Course.objects.select_related('platform')
            .annotate(avg_rating=Avg('reviews__rating'),
                      reviews_count=Count('reviews'))
            .order_by('title'))


def index(request):
    return render(request, 'courses/index.html',
                  {'courses': courses_with_rating()})


def course_detail(request, pk):
    course = get_object_or_404(courses_with_rating(), pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.course = course
            review.save()
            return redirect('course_detail', pk=course.pk)
    else:
        form = ReviewForm()
    return render(request, 'courses/course_detail.html',
                  {'course': course, 'reviews': course.reviews.all(), 'form': form})


def recommended(request):
    courses = courses_with_rating().filter(avg_rating__gt=4.5)
    return render(request, 'courses/recommended.html', {'courses': courses})
