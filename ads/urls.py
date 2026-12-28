from django.urls import path
from . import views

app_name = "ads"
urlpatterns = [
    path("", views.MainPage, name="MainPage"),
    path("<int:title_id>/", views.DetailPage, name="detail")
    ]