from rest_framework import serializers
from .models import Favorite

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = "__all__"
        read_only_fields = ['user']
    
    def validate_image_url(self, value):
        if not value:
            raise serializers.ValidationError("Image URL is required")
        return value