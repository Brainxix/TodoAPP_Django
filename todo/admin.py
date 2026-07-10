from django.contrib import admin
from .models import Tasks

# Register your models here.
# admin.site.register(Tour)

#class based filtered
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "description", "completed")
    search_fields = ("title", "description")
    list_filter = ("completed",)