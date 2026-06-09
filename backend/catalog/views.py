from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .compatibility import get_compatibility_issues
from .models import Component
from .serializers import ComponentSerializer


@api_view(["GET"])
def components(request):
    """GET /api/components?category=&search=&sort=price_asc|price_desc"""
    category = request.query_params.get("category")
    search = request.query_params.get("search")
    sort = request.query_params.get("sort")

    qs = Component.objects.all()
    if category:
        qs = qs.filter(category=category)
    if search:
        qs = qs.filter(name__icontains=search)

    if sort == "price_desc":
        qs = qs.order_by("-price")
    elif sort == "price_asc":
        qs = qs.order_by("price")
    else:
        qs = qs.order_by("category", "price")

    return Response(ComponentSerializer(qs, many=True).data)


@api_view(["GET"])
def component_detail(request, pk):
    """GET /api/components/<id>"""
    try:
        component = Component.objects.get(pk=pk)
    except Component.DoesNotExist:
        return Response({"error": "Component not found"}, status=status.HTTP_404_NOT_FOUND)
    return Response(ComponentSerializer(component).data)


@api_view(["GET"])
def categories(request):
    """GET /api/categories -> distinct category names, ordered."""
    names = (
        Component.objects.order_by("category")
        .values_list("category", flat=True)
        .distinct()
    )
    return Response(list(names))


@api_view(["GET"])
def category_components(request, category):
    """GET /api/categories/<category>/components -> parts in a category by price."""
    qs = Component.objects.filter(category=category).order_by("price")
    return Response(ComponentSerializer(qs, many=True).data)


@api_view(["POST"])
def compatibility(request):
    """POST /api/compatibility  body: {"parts": {"CPU": {...}, ...}}"""
    parts = request.data.get("parts")
    if not isinstance(parts, dict):
        return Response(
            {"error": '"parts" object is required'},
            status=status.HTTP_400_BAD_REQUEST,
        )
    return Response({"issues": get_compatibility_issues(parts)})
