from django_elasticsearch_dsl import Document, fields
from .models import Product
from django_elasticsearch_dsl.registries import registry


@registry.register_document
class ProductDocument(Document):
    title = fields.TextField()
    description = fields.TextField()
    price = fields.FloatField()
    image = fields.TextField()
    created_at = fields.DateField()

    class Index:
        name = 'products'

    class Django:
        model = Product
        fields = []

    # kichik tekshirish qisimlar
    def prepare_image(self, instance):
        if instance.image:
            return instance.image.url
        return ''

    def prepare_price(self, instance):
        return float(instance.price)

    def prepare_created_at(self, instance):
        if instance.created_at:
            return instance.created_at.isoformat()
        return None
