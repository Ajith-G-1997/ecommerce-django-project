from django.views.generic import View, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator
from products.models import Product
from .models import Cart, CartItem


def get_or_create_cart(request):
    """Helper function to get or create cart"""
    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    cart, created = Cart.objects.get_or_create(session_key=session_key)
    return cart


class CartDetailView(TemplateView):
    """Display shopping cart"""
    template_name = 'cart/detail.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cart = get_or_create_cart(self.request)
        context['cart'] = cart
        return context


@method_decorator(require_POST, name='dispatch')
class CartAddView(View):
    """Add product to cart - Login required"""
    
    def post(self, request, product_id):
        if not request.user.is_authenticated:
            messages.warning(request, 'Please login to add products to cart.')
            return redirect('accounts:login')
        
        product = get_object_or_404(Product, id=product_id)
        cart = get_or_create_cart(request)
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        
        if not created:
            cart_item.quantity += 1
        cart_item.save()
        
        messages.success(request, f'{product.name} added to cart successfully!')
        return redirect('cart:cart_detail')


@method_decorator(require_POST, name='dispatch')
class CartRemoveView(View):
    """Remove product from cart"""
    
    def post(self, request, product_id):
        cart = get_or_create_cart(request)
        product = get_object_or_404(Product, id=product_id)
        cart_item = get_object_or_404(CartItem, cart=cart, product=product)
        cart_item.delete()
        
        messages.success(request, f'{product.name} removed from cart.')
        return redirect('cart:cart_detail')


class CartUpdateView(View):
    """Update cart item quantity"""
    
    def post(self, request, product_id):
        quantity = int(request.POST.get('quantity', 1))
        cart = get_or_create_cart(request)
        product = get_object_or_404(Product, id=product_id)
        cart_item = get_object_or_404(CartItem, cart=cart, product=product)
        cart_item.quantity = quantity
        cart_item.save()
        
        messages.success(request, 'Cart updated successfully!')
        return redirect('cart:cart_detail')
