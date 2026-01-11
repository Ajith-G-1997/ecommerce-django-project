from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from .models import Category, Product


class ProductListView(ListView):
    """Display all products or products by category"""
    model = Product
    template_name = 'products/product/list.html'
    context_object_name = 'products'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = Product.objects.filter(available=True)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            category = get_object_or_404(Category, slug=category_slug)
            queryset = queryset.filter(category=category)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            context['category'] = get_object_or_404(Category, slug=category_slug)
        return context


class ProductDetailView(DetailView):
    """Display product details"""
    model = Product
    template_name = 'products/product/detail.html'
    context_object_name = 'product'
    pk_url_kwarg = 'id'
    
    def get_queryset(self):
        return Product.objects.filter(available=True)


# Admin Views for Product CRUD
class ProductCreateView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, CreateView):
    """Admin: Create new product"""
    model = Product
    template_name = 'products/admin/product_form.html'
    fields = ['category', 'name', 'slug', 'image', 'description', 'price', 'available', 'stock']
    success_message = "Product created successfully!"
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser
    
    def get_success_url(self):
        return reverse_lazy('products:admin_product_list')


class ProductUpdateView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, UpdateView):
    """Admin: Update product"""
    model = Product
    template_name = 'products/admin/product_form.html'
    fields = ['category', 'name', 'slug', 'image', 'description', 'price', 'available', 'stock']
    pk_url_kwarg = 'id'
    success_message = "Product updated successfully!"
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser
    
    def get_success_url(self):
        return reverse_lazy('products:admin_product_list')


class ProductDeleteView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, DeleteView):
    """Admin: Delete product"""
    model = Product
    template_name = 'products/admin/product_confirm_delete.html'
    pk_url_kwarg = 'id'
    success_message = "Product deleted successfully!"
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser
    
    def get_success_url(self):
        return reverse_lazy('products:admin_product_list')


class AdminProductListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    """Admin: List all products for management"""
    model = Product
    template_name = 'products/admin/product_list.html'
    context_object_name = 'products'
    paginate_by = 20
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser
