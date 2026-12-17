from django import forms

from .models import Review


class ReviewForm(forms.ModelForm):
    rating = forms.TypedChoiceField(
        label='Оценка', coerce=int,
        choices=[(i, f'{i}') for i in range(5, 0, -1)])

    class Meta:
        model = Review
        fields = ('author_name', 'rating', 'text')
        widgets = {'text': forms.Textarea(attrs={'rows': 4})}
