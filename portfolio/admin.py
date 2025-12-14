from django.contrib import admin
from .models import ContactMessage

from .models import AlbumCategory, Photo

class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 3

class AlbumCategoryAdmin(admin.ModelAdmin):
    inlines = [PhotoInline]
    list_display = ('name',)

admin.site.register(AlbumCategory, AlbumCategoryAdmin)
admin.site.register(Photo)
admin.site.register(ContactMessage)



