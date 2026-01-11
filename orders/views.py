from django.views.generic import ListView, CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Order, OrderItem
from cart.models import Cart, CartItem


def get_or_create_cart(request):
    """Helper function to get or create cart"""
    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    cart, created = Cart.objects.get_or_create(session_key=session_key)
    return cart


class OrderCreateView(LoginRequiredMixin, CreateView):
    """Create new order - Login required"""
    model = Order
    template_name = 'orders/order/create.html'
    fields = ['first_name', 'last_name', 'email', 'address', 'postal_code', 'city']
    
    def form_valid(self, form):
        cart = get_or_create_cart(self.request)
        cart_items = CartItem.objects.filter(cart=cart)
        
        if not cart_items.exists():
            messages.warning(self.request, 'Your cart is empty!')
            return redirect('cart:cart_detail')
        
        # Set user for the order
        form.instance.user = self.request.user
        
        # Save order
        order = form.save()
        
        # Create order items
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                price=cart_item.product.price,
                quantity=cart_item.quantity,
            )
        
        # Clear cart
        cart_items.delete()
        
        messages.success(self.request, f'Order #{order.id} placed successfully!')
        return redirect('orders:order_created', pk=order.id)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cart = get_or_create_cart(self.request)
        context['cart'] = cart
        return context


class OrderCreatedView(LoginRequiredMixin, TemplateView):
    """Display order confirmation"""
    template_name = 'orders/order/created.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        order_id = self.kwargs.get('pk')
        context['order'] = Order.objects.get(pk=order_id)
        return context


class OrderListView(LoginRequiredMixin, ListView):
    """List user's orders - Login required"""
    model = Order
    template_name = 'orders/order/list.html'
    context_object_name = 'orders'
    paginate_by = 10
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created')
