from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Product, Category


@admin.register(Product)
class ProductAdmin(ImportExportModelAdmin):
    list_display = ("id", "title", "price", "category", "created_at")
    search_fields = ("title", "category__title")
    list_filter = ("category", "created_at")
    ordering = ("-created_at",)


@admin.register(Category)
class CategoryAdmin(ImportExportModelAdmin):
    list_display = ("id", "title", "description")
    search_fields = ("title",)
