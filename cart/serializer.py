from django.db import models
from rest_framework.views import APIView
from rest_framework import serializers
from rest_framework.request import Request
from rest_framework.permissions import AllowAny
from backend.models import Product
from .models import Cart, CartItem

# Product serializer
class productSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

# Cart serializer
class cartSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'


class productlistview(APIView):
    permission_classes = [AllowAny]

    def get(self, request: Request):
        products = Product.objects.all()
        serializer = productSerializer(products, many=True)
        return Response(serializer.data)




