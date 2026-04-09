from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = [
            'title','slug','category','tags',
            'featured_image','content',
            'status','publish_date'
        ]

        widgets = {
            'publish_date': forms.DateTimeInput(attrs={'type':'datetime-local'})
        }

