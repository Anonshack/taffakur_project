from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import (
    ProductViewSet,
    CategoryViewSet,
    ForSearch
)

router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'categories', CategoryViewSet)

urlpatterns = [
    path('products/search/', ForSearch.as_view(), name='product-search'),
]

urlpatterns += router.urls
