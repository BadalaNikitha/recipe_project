from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Recipe


@api_view(['POST'])
def add_recipe(request):
    name = request.data.get('name')
    description = request.data.get('description')

    if not name or not description:
        return Response({"error": "Name and description required"}, status=400)

    recipe = Recipe.objects.create(
        name=name,
        description=description
    )

    return Response({
        "id": recipe.id,
        "name": recipe.name,
        "description": recipe.description
    })


@api_view(['GET'])
def search_recipes(request):
    query = request.GET.get('q')

    recipes = Recipe.objects.filter(name__icontains=query)

    data = []
    for recipe in recipes:
        data.append({
            "id": recipe.id,
            "name": recipe.name,
            "description": recipe.description
        })

    return Response(data)
