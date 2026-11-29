from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter
from rest_framework.pagination import PageNumberPagination

from logistic.models import Product, Stock
from logistic.serializers import ProductSerializer, StockSerializer


class DefaultPagination(PageNumberPagination):
    page_size = 10


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = (SearchFilter,)
    search_fields = ('title', 'description')
    pagination_class = DefaultPagination


class StockViewSet(ModelViewSet):
    queryset = Stock.objects.all()
    serializer_class = StockSerializer
    filter_backends = (SearchFilter,)
    search_fields = ('positions__product__title', 'positions__product__description')
    pagination_class = DefaultPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        product_id = self.request.query_params.get('products')
        if product_id:
            queryset = queryset.filter(positions__product_id=product_id)
        return queryset.distinct()
