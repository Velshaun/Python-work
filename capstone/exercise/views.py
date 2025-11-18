from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render, get_object_or_404, reverse

from .models import Exercise, Muscle


def index(request):
    if request.method == 'POST':
        muscle = Muscle.objects.get(name=request.POST['user_exercise_search'])
        context = {
            'exercises': muscle.exercise.all()
        }
        return render(request, 'index.html', context)
    return render(request, 'index.html')
