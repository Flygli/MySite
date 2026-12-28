from django.contrib import admin
from polls.models import Choice, Question

class ChoiceAdmin(admin.ModelAdmin):
    list_display = ("choice_text", "question", "votes")
    
# Register your models here.
admin.site.register(Question)
admin.site.register(Choice, ChoiceAdmin)
