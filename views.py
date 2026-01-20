from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def health_check(request):
    return Response({'status': 'healthy'})

class ProductViewSet(viewsets.ViewSet):
    def list(self, request):
        return Response([
            {'id': 1, 'name': 'Product 1', 'quantity': 100},
            {'id': 2, 'name': 'Product 2', 'quantity': 50}
        ])
    
    def create(self, request):
        return Response(request.data, status=201)

class OrderViewSet(viewsets.ViewSet):
    def list(self, request):
        return Response([])
    
    def create(self, request):
        return Response(request.data, status=201)

class StockViewSet(viewsets.ViewSet):
    def list(self, request):
        return Response([])
