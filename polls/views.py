#from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from polls.models import Question, Choice

def index(request):
    question = Question.objects.annotate(choice_count=Count("choice")).order_by("-choice_count")
    context = {"question": question}

    return render(request, "polls/index.html", context)

def detail(request, question_id):
    question = get_object_or_404(Question, id = question_id)
    choice = Choice.objects.filter(question_id=question_id).order_by("-votes")
    context = {"question": question,"choice": choice}

    return render(request, "polls/detail.html", context)