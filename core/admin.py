from django.contrib import admin

# Register your models here.
class TodoAdmin(admin.ModelAdmin):
    list_display = ["title", "description", "completed","status"]