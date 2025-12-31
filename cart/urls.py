from django.urls import path

from .views import *
urlpatterns = [
    path('', cart_summary ,name='cart_summary'),
    path('add/<int:product_id>/', cart_add,name='cart_add'),
    path('remove/', cart_remove ,name='cart_remove'),
    path('update/', cart_update ,name='cart_update'),
]
