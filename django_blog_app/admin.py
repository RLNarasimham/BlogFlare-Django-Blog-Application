from django.contrib import admin
from django_blog_app.models import Post,Category

# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display=['ps_title','ps_image','two_line_desc','ps_author','ps_created_at']
    prepopulated_fields={'ps_slug':('ps_title',)}
    search_fields=['ps_title','ps_author','ps_content']
# OR
# admin.site.register(Post,PostAdmin)


# @admin.register(Category)
# OR
class CategoryAdmin(admin.ModelAdmin):
    list_display=['name']
    search_fields=['name']

admin.site.register(Category,CategoryAdmin)

