from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100,unique=True)
    def __str__(self):
        return self.name

class Post(models.Model):
    ps_title=models.CharField(max_length=150)
    ps_slug=models.SlugField(max_length=200,unique=True,blank=True)
    ps_image=models.ImageField(upload_to='posts/')
    ps_category=models.ForeignKey(Category, on_delete=models.SET_NULL,null=True,blank=True)
    two_line_desc=models.CharField(max_length=300)
    ps_content=models.TextField()
    ps_author=models.CharField(max_length=100,default='Admin')
    ps_created_at=models.DateTimeField(auto_now_add=True)
    ps_updated_at=models.DateTimeField(auto_now=True)
    ps_views=models.PositiveIntegerField(default=0)

    class Meta:
        ordering=['-ps_created_at']

    def __str__(self):
        return self.ps_title