from django import forms
from django_blog_app.models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model=Post
        fields=['ps_title','ps_slug','ps_image','ps_category','two_line_desc','ps_content','ps_author']
        widgets={
            'ps_title':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Title of the Post..'}),
            'ps_slug':forms.TextInput(attrs={'class':'form-control','placeholder':'my-post-title'}),
            'ps_image':forms.ClearableFileInput(attrs={'class':'form-control'}),
            'ps_category':forms.Select(attrs={'class':'form-control'}),
            'two_line_desc':forms.Textarea(attrs={'class':'form-control','rows':2,'placeholder':'Short 2-line description..'}),
            'ps_content':forms.Textarea(attrs={'class':'form-control','rows':15,'placeholder':'Enter full post content here..'}),
            'ps_author':forms.TextInput(attrs={'class':'form-control'}),
        }

class AdminLoginForm(forms.Form):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your username here..'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter your password here..'}))