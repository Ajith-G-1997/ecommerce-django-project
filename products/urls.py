from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    # Public views
    path('', views.ProductListView.as_view(), name='product_list'),
    path('<slug:category_slug>/', views.ProductListView.as_view(), name='product_list_by_category'),
    path('<int:id>/<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
    
    # Admin views
    path('admin/products/', views.AdminProductListView.as_view(), name='admin_product_list'),
    path('admin/products/create/', views.ProductCreateView.as_view(), name='admin_product_create'),
    path('admin/products/<int:id>/update/', views.ProductUpdateView.as_view(), name='admin_product_update'),
    path('admin/products/<int:id>/delete/', views.ProductDeleteView.as_view(), name='admin_product_delete'),
]
