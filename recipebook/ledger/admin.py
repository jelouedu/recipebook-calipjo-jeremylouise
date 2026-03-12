from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User

from .models import Ingredient, Recipe, RecipeIngredient, Profile, RecipeImage


class RecipeIngredientInLine(admin.TabularInline):
    model = RecipeIngredient


class RecipeImageInline(admin.StackedInline):
    model = RecipeImage


class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inlines = [
        RecipeIngredientInLine, 
        RecipeImageInline
        ]


class IngredientAdmin(admin.ModelAdmin):
    model = Ingredient


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False


class UserAdmin(BaseUserAdmin):
    inlines = [
        ProfileInline,
    ]


admin.site.unregister(User)
admin.site.register(User, UserAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(Ingredient, IngredientAdmin)

