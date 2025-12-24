from django.contrib.auth.decorators import login_required
from urllib import request
from django.contrib.auth import login
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth.models import User  
from .models import Cart, CartItem
from backend.models import Product, Order, OrderItem
from .serializer import productlistview
from django.http import JsonResponse
from django.contrib import messages
 

@login_required
def add_to_cart(request, product_id):
    product_obj = get_object_or_404(Product, id=product_id)  # Corrected 'product' to 'Product'
    user_cart, _ = Cart.objects.get_or_create(user=request.user)  # Use 'user' instead of 'User'
    cart_item, created = CartItem.objects.get_or_create(
        cart=user_cart,  # Link to the user's cart
        product=product_obj,  # Pass the product object
        defaults={'quantity': 1}  # Default quantity
    )
    if not created:
        cart_item.quantity += 1  # Increment quantity if the item already exists
        cart_item.save()
    return redirect('view_cart')  # Redirect to the cart view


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
        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product_name=product_name,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += int(quantity)
            cart_item.save()
        return Response({'status': 'Product added to cart'})    
    

@login_required
def view_cart(request):
    user_cart = CartItem.objects.filter(cart__user=request.user)  # Fetch cart items for the logged-in user
    items = []
    total = 0

    for item in user_cart:
        item_total = item.product.price * item.quantity
        total += item_total
        items.append({
            'id': item.id,  # Include the CartItem ID
            'product': item.product,
            'quantity': item.quantity,
            'item_total': item_total
        })

    return render(request, 'cart/view_cart.html', {'items': items, 'total': total})
    
@login_required
def remove_from_cart(request, item_id):
    try:
        cart_item = CartItem.objects.get(id=item_id, cart__user=request.user)
        cart_item.delete()
        messages.success(request, "Item removed from cart successfully.")
    except CartItem.DoesNotExist:
        messages.error(request, "The item does not exist or does not belong to your cart.")
    return redirect('view_cart') 

from django.shortcuts import redirect
from django.views.decorators.http import require_POST

@require_POST
def update_cart(request, product_id):
    quantity = int(request.POST.get('quantity', 1))
    cart_item = CartItem.objects.get(product_id=product_id, cart__user=request.user)
    cart_item.quantity = quantity
    cart_item.save(update_fields=['quantity'])  # Save the updated quantity

    # Recalculate totals
    cart = cart_item.cart
    total_items = sum(item.quantity for item in cart.cartitem_set.all())
    total_price = sum(item.quantity * item.product.price for item in cart.cartitem_set.all())

    return JsonResponse({
        'item_total': cart_item.quantity * cart_item.product.price,
        'total_items': total_items,
        'total_price': total_price
    })
                                              
class cartview(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        cart_items = Cart.objects.filter(user=request.user)
        serializer = cartSerializer(cart_items, many=True)
        return Response(serializer.data)
    
    
class updatecartview(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request, cart_id):
        cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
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
            cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
            cart_item.delete()
            return Response({'status': 'Item removed from cart'})
        except:
            return Response({'error': 'Cart item not found'}, status=404)
    
    
class createorderview(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        cart_items = Cart.objects.filter(user=request.user)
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

@login_required
def clear_cart(request):
    cart = Cart.objects.filter(user=request.user).first()
    if cart:
        CartItem.objects.filter(cart=cart).delete()
    return redirect('view_cart')

class order_summary_view(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        Total_items = 0
        Total_Price = 0 
        cart_items = Cart.objects.filter(user=request.user)
        for item in cart_items:
            Total_items += item.quantity
            Total_Price += item.quantity * item.product.price
        return Response({
            'total_items': Total_items,
            'total_price': Total_Price
        })


