from django.shortcuts import render
    
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics, permissions

from .models import Favorite
from .serializers import FavoriteSerializer
from .services import get_random_dog, get_dog_by_breed

# 🌐 External APIs (Public)

class RandomDogView(APIView):
    def get(self, request):
        data = get_random_dog()

        if "error" in data:
            return Response(data, status=503)

        return Response(data, status=200)

class BreedDogView(APIView):
    def get(self, request, breed):
        return Response(get_dog_by_breed(breed))


# ❤️ Favorites (Protected)

class FavoriteListCreateView(generics.ListCreateAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Favorite.objects.filter(user=self.request.user).order_by('-created_at')

        tags = self.request.query_params.get('tags')

        if tags:
            queryset = [
                obj for obj in queryset
                if tags in obj.tags
            ]

        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FavoriteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)