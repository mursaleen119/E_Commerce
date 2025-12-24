from django.contrib.auth.decorators import login_required

# User order page view
@login_required
def user_orders_view(request):
    user_orders = order.objects.filter(user=request.user)
    return render(request, 'user_orders.html', {'orders': user_orders})
from urllib import request
from django.contrib.auth import login
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from .forms import UnifieldUserForm
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth.models import User


from .models import Product, Cart, Order, OrderItem    
from .serialisers import productSerializer, cartSerializer, orderSerializer, orderitemSerializer

def product_list(request):
    products = product.objects.all()
    return render(request, 'product_list.html', {'products': products})


def signup_view(request):
    if request.method == 'POST':
        form = UnifieldUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
        return redirect('home')
    else:
        form = UnifieldUserForm()
    return render(request, 'registration/signup.html', {'form': form})

# Show products on home page after login
@login_required
def home_with_products(request):
    products = product.objects.all()
    return render(request, 'home.html', {'products': products})

def home_view(request):
    products = Product.objects.all()  # Fetch all products
    return render(request, 'home.html', {'products': products})  # Pass products to the template


class productlistview(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        products = product.objects.all()
        serializer = productSerializer(products, many=True)
        return Response(serializer.data)
    
class addtocartview(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)  
        
        product_name = get_object_or_404(product, id=product_id)
        cart_item, created = cart.objects.get_or_create(
            user=request.user,
            product_name=product_name,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += int(quantity)
            cart_item.save()
        return Response({'status': 'Product added to cart'})    
    

class cartview(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        cart_items = cart.objects.filter(user=request.user)
        serializer = cartSerializer(cart_items, many=True)
        return Response(serializer.data)
    
    
class updatecartview(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request, cart_id):
        cart_item = get_object_or_404(cart, id=cart_id, user=request.user)
        quantity = request.data.get('quantity')
        if quantity is not None:
            cart_item.quantity = int(quantity)
            cart_item.save()
            return Response({'status': 'Cart updated'})
        return Response({'error': 'Invalid data'}, status=400)
    
class deletecartitemview(APIView):
    permission_classes = [IsAuthenticated]
    
    def delete(self, request, cart_id):
        try:
            cart_item = get_object_or_404(cart, id=cart_id, user=request.user)
            cart_item.delete()
            return Response({'status': 'Item removed from cart'})
        except:
            return Response({'error': 'Cart item not found'}, status=404)
    
    
class createorderview(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        cart_items = cart.objects.filter(user=request.user)
        if not cart_items.exists():
            return Response({'error': 'Cart is empty'}, status=400)
        
        total_price = sum(item.product_name.price * item.quantity for item in cart_items)
        order_instance = order.objects.create(user=request.user, total_price=total_price)
        
        for item in cart_items:
            OrderItem.objects.create(
                order=order_instance,
                product=item.product_name,
                quantity=item.quantity,
                price=item.product_name.price
            )
        cart_items.delete()
        return Response({'status': 'Order created', 'order_id': order_instance.id})

