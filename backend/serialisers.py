from rest_framework import serializers
from .models import Product, Cart, Order, OrderItem   

class productSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        
        
class cartSerializer(serializers.ModelSerializer):
    product = productSerializer()     
    

class Meta:
        model = Cart
        fields = '__all__'
        
class orderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'
        
        
class orderitemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'

