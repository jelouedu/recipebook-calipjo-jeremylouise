from django.urls import reverse_lazy
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import RecipeForm, RecipeImageForm
from .models import Recipe, RecipeImage


class RecipeCreateView(LoginRequiredMixin, CreateView):
    model = Recipe
    context_object_name = 'recipes'
    template_name = 'recipe_create.html'
    form_class = RecipeForm

    def form_valid(self, form):
        form.instance.author = self.request.user.profile
        return super().form_valid(form)


class RecipeImageCreateView(LoginRequiredMixin, CreateView):
    model = RecipeImage
    context_object_name = 'images'
    template_name = 'recipe_add_image.html'
    form_class = RecipeImageForm

    def get_success_url(self):
        return reverse_lazy(
            'ledger:recipe_detail', 
            kwargs={'pk': self.object.recipe.pk}
        )
    
    def form_valid(self, form):
        form.instance.recipe = Recipe.objects.get(pk=self.kwargs["pk"])
        return super().form_valid(form)


class RecipeListView(ListView):
    model = Recipe
    context_object_name = "recipes"
    template_name = 'recipe_list.html'


class RecipeDetailView(LoginRequiredMixin, DetailView):
    model = Recipe
    context_object_name = "recipe"
    template_name = 'recipe_detail.html'
    redirect_field_name = 'accounts/login'

    