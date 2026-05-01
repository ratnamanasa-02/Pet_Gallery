from django.urls import path
from .views import *

urlpatterns = [
    path('dogs/random/', RandomDogView.as_view()),
    path('dogs/breed/<str:breed>/', BreedDogView.as_view()),

    path('favorites/', FavoriteListCreateView.as_view()),
    path('favorites/<int:pk>/', FavoriteDetailView.as_view()),
]