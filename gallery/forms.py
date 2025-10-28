from django import forms
from .models import Image, Comment
from django.core.exceptions import ValidationError

class ImageForm(forms.ModelForm):
    class Meta:
        model = Image
        fields = ['title', 'image', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Image title'}),
            'tags': forms.TextInput(attrs={'placeholder': 'Comma-separated tags'}),
        }

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image:
            # 5MB max size
            if image.size > 5 * 1024 * 1024:
                raise ValidationError("Image file too large (max 5MB).")
            
            # Accept only common image types
            valid_mime_types = ['image/jpeg', 'image/png', 'image/gif']
            if image.content_type not in valid_mime_types:
                raise ValidationError("Unsupported file type. Only JPEG, PNG, and GIF are allowed.")
        return image


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Write a comment...'}),
        }
