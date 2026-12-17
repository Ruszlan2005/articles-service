from django.contrib import admin

from .models import Course, Platform, Review


@admin.register(Platform)
class PlatformAdmin(admin.ModelAdmin):
    list_display = ('name', 'url')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'platform')
    list_filter = ('platform',)
    search_fields = ('title',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('course', 'rating', 'author_name', 'created_at')
    list_filter = ('rating', 'course')
