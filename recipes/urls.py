from django.urls import path
from .views import RecipeViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'recipes' ,  RecipeViewSet)
urlpatterns = router.urls