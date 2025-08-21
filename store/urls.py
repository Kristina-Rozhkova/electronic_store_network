from django.urls import path
from store.apps import StoreConfig
from store.views import (ProductCreateAPIView, ProductListAPIView, ProductRetrieveAPIView, ProductUpdateAPIView, ProductDestroyAPIView, NetworkNodeListAPIView, NetworkNodeCreateAPIView, NetworkNodeDestroyAPIView,
                         NetworkNodeRetrieveAPIView, NetworkNodeUpdateAPIView)

app_name = StoreConfig.name

urlpatterns = [
    path('products/', ProductListAPIView.as_view(), name='products_list'),
    path('products/create/', ProductCreateAPIView.as_view(), name='product_create'),
    path('products/<int:pk>/detail/', ProductRetrieveAPIView.as_view(), name='product_detail'),
    path('products/<int:pk>/update/', ProductUpdateAPIView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', ProductDestroyAPIView.as_view(), name='product_delete'),

    path('network_nodes/', NetworkNodeListAPIView.as_view(), name='network_nodes_list'),
    path('network_nodes/create/', NetworkNodeCreateAPIView.as_view(), name='network_nodes_create'),
    path('network_nodes/<int:pk>/detail/', NetworkNodeRetrieveAPIView.as_view(), name='network_nodes_detail'),
    path('network_nodes/<int:pk>/update/', NetworkNodeUpdateAPIView.as_view(), name='network_nodes_update'),
    path('network_nodes/<int:pk>/delete/', NetworkNodeDestroyAPIView.as_view(), name='network_nodes_delete'),
]