from django.urls import path

from . import views

urlpatterns = [
    path("components", views.components),
    path("components/<int:pk>", views.component_detail),
    path("categories", views.categories),
    path("categories/<str:category>/components", views.category_components),
    path("compatibility", views.compatibility),
]
