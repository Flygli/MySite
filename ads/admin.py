from django.contrib import admin
from ads.models import Ad


class AdAdmin(admin.ModelAdmin):
    list_display = ("title", "price","description", "date_of_pub")
    
# Register your models here.
admin.site.register(Ad, AdAdmin)