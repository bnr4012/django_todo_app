from django.contrib import admin
from .models import Task
# Register your models here.
class TaskAdmin(admin.ModelAdmin):#not model
    list_display=('task','is_completed','created_at','updated_at')#list_display not attribute
admin.site.register(Task,TaskAdmin)
#here task is oveeride with the is_completed and the created at adn=nd the updated at thats it