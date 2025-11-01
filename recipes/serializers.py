from rest_framework import serializers
from .models import Recipe, Ingredient

class IngredientSerializer (serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = '__all__'

class RecipeSerializer (serializers.ModelSerializer):
    ingredients =IngredientSerializer(many = True , read_only = True)
    class Meta:
        model = Recipe
        fields = '__all__'
    def get_image_url(self,obj):
        request = self.context.get('request')
        if obj.image:
            return request.build_absolute_uri(obj.image.url)
        return None