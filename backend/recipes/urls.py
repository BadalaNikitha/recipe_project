from django.urls import path
from .views import add_recipe, search_recipes

urlpatterns = [
    path('add/', add_recipe),
    path('search/', search_recipes),
]
