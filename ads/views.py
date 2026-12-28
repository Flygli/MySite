from django.shortcuts import render, get_object_or_404
from ads.models import Ad

"""
две вьюшки:
1) выводит реки обьявлений
(главная страница со всеми обьявлениями)
2) открывает обьявление и показывает его описание
и все данные по нему
"""
def MainPage(request):
    ad = Ad.objects.order_by("-date_of_pub")
    page = {"ad": ad}

    return render(request, "ads/MainPage.html", page)

def DetailPage(request, title_id):
    ad = get_object_or_404(Ad, id = title_id)
    page = {"ad": ad}

    return render(request, "ads/detail.html", page)