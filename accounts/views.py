from django.views.generic import CreateView, View
from django.contrib.auth.views import LoginView
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import TemplateView


class RegisterView(CreateView):
    """User registration"""
    form_class = UserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:dashboard')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        messages.success(self.request, f'Welcome {self.object.username}! Account created successfully.')
        return response


class CustomLoginView(LoginView):
    """Custom login view"""
    template_name = 'accounts/login.html'
    
    def get_success_url(self):
        # Redirect to appropriate dashboard
        if self.request.user.is_staff or self.request.user.is_superuser:
            return reverse_lazy('accounts:admin_dashboard')
        return reverse_lazy('accounts:dashboard')


class LogoutView(View):
    """Logout view"""
    
    def get(self, request):
        logout(request)
        messages.success(request, 'You have been successfully logged out.')
        return redirect('products:product_list')


class CustomerDashboardView(LoginRequiredMixin, TemplateView):
    """Customer dashboard"""
    template_name = 'accounts/customer_dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from orders.models import Order
        from cart.models import Cart, CartItem
        
        # Get user's recent orders
        context['recent_orders'] = Order.objects.filter(user=self.request.user).order_by('-created')[:5]
        context['total_orders'] = Order.objects.filter(user=self.request.user).count()
        
        # Get cart info
        if self.request.session.session_key:
            try:
                cart = Cart.objects.get(session_key=self.request.session.session_key)
                context['cart_items_count'] = CartItem.objects.filter(cart=cart).count()
            except Cart.DoesNotExist:
                context['cart_items_count'] = 0
        else:
            context['cart_items_count'] = 0
        
        return context


class AdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    """Admin dashboard"""
    template_name = 'accounts/admin_dashboard.html'
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from products.models import Product, Category
        from orders.models import Order
        from django.contrib.auth.models import User
        
        # Statistics
        context['total_products'] = Product.objects.count()
        context['total_categories'] = Category.objects.count()
        context['total_orders'] = Order.objects.count()
        context['total_users'] = User.objects.count()
        context['pending_orders'] = Order.objects.filter(status='pending').count()
        context['recent_orders'] = Order.objects.all().order_by('-created')[:10]
        context['recent_products'] = Product.objects.all().order_by('-created')[:10]
        
        return context
