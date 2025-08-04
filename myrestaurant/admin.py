from django.contrib import admin

# Register your models here.
from django.contrib import admin
from . import models


# Register your models here.
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("meal", "status")
    list_filter = ("status",)
    search_fields = ("meal", "description")

admin.site.register(models.Item, MenuItemAdmin)