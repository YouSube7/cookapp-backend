from django.db import models

class Recipe (models.Model):
    title = models.CharField(max_length = 255)
    description = models.TextField()
    category = models.CharField(max_length = 100)
    calories = models.CharField(max_length = 100)
    time_cook = models.CharField(max_length = 100)
    image = models.ImageField(upload_to = 'recipes')
    def __str__(self):
        return self.title

class Ingredient (models.Model):
    recipe = models.ForeignKey(Recipe , related_name = 'ingredients' , on_delete = models.CASCADE)
    name = models.CharField(max_length = 100)
    image = models.ImageField(upload_to = 'ingredients' , blank = True , null = True)
    amount = models.CharField(max_length = 100)
    def __str__(self):
        return f"{self.name} ({self.amount})"
