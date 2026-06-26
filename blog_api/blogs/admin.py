from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'title',
        'created_at',
        'updated_at'
        )
    

    search_fields = (
        'title', 
        'content'
        )
    

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'post',
        'user',
        'content',
        'created_at'
        )
    

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'post',
        'user',
        'created_at'
        )
    
