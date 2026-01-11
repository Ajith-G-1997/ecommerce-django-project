from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('create/', views.OrderCreateView.as_view(), name='order_create'),
    path('created/<int:pk>/', views.OrderCreatedView.as_view(), name='order_created'),
    path('', views.OrderListView.as_view(), name='order_list'),
]
