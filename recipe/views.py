from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Recipe

def recipes(request):
    if request.method == 'POST':
        data = request.POST
        recipe_image = request.FILES.get('recipe_image')
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')

        # Validation
        if not recipe_image:
            messages.error(request, "Please upload an image")
            return redirect('/')
        
        if not recipe_name or not recipe_description:
            messages.error(request, "All fields are required")
            return redirect('/')

        try:
            Recipe.objects.create(
                recipe_image=recipe_image,
                recipe_name=recipe_name,
                recipe_description=recipe_description,
            )
            messages.success(request, "Recipe added successfully!")
        except Exception as e:
            messages.error(request, f"Error uploading: {str(e)}")
        
        return redirect('/')

    queryset = Recipe.objects.all()
    if request.GET.get('search'):
        queryset = queryset.filter(recipe_name__icontains=request.GET.get('search'))

    context = {'recipes': queryset}
    return render(request, 'recipes.html', context)



def delete_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    recipe.delete()
    messages.success(request, "Recipe deleted successfully!")
    return redirect('/')


def update_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.method == 'POST':
        data = request.POST
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')
        recipe_image = request.FILES.get('recipe_image')

        if recipe_name and recipe_description:
            recipe.recipe_name = recipe_name
            recipe.recipe_description = recipe_description
            if recipe_image:
                recipe.recipe_image = recipe_image
            recipe.save()
            messages.success(request, "Recipe updated successfully!")
            return redirect('/')
        else:
            messages.error(request, "Name and description are required")

    context = {'recipe': recipe}
    return render(request, 'update_recipe.html', context)