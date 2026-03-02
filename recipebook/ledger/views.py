from django.shortcuts import render
from .models import Recipe
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView


class RecipeListView(ListView):
    model = Recipe
    context_object_name = 'recipes'
    template_name = 'recipe_list.html'

class RecipeDetailView(DetailView):
    model = Recipe
    context_object_name = "recipe"
    template_name = 'recipe_detail.html'


