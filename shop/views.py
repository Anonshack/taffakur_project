from elasticsearch.dsl.query import MultiMatch
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Category
from rest_framework import permissions
from .models import Product
from .serializers import (
    ProductSerializer,
    CategorySerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]


from rest_framework.views import APIView
from rest_framework.response import Response
from .documents import ProductDocument

class ForSearch(APIView):
    def get(self, request):
        q = request.GET.get("q")
        if not q:
            return Response({"error": "No query provided"}, status=400)

        s = ProductDocument.search().query(
            MultiMatch(query=q, fields=['title', 'description'])
        )
        qs = s.to_queryset()

        results = []
        for obj in qs:
            results.append({
                "id": obj.id,
                "title": obj.title,
                "description": obj.description,
                "price": float(obj.price),
                "image": request.build_absolute_uri(obj.image.url) if obj.image else None,
                "created_at": obj.created_at.isoformat() if obj.created_at else None,
            })

        return Response({"results": results})
