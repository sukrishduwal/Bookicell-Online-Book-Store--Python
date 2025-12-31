from django.shortcuts import render,get_object_or_404,redirect  
from .cart import Cart
from home.models import Product
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST

# Create your views here.

def cart_summary(request):
    #get the cart
    cart= Cart(request)
    cart_items = cart.get_items()
    return render(request, 'cart_summary.html', {'cart': cart, 'cart_items': cart_items})



@require_POST
def cart_add(request, product_id):
    cart = Cart(request)

    try:
        product = get_object_or_404(Product, id=product_id)
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product does not exist'}, status=404)

    quantity = int(request.POST.get('product_quantity', 1))

    cart.add(product=product, quantity=quantity)

    return JsonResponse({
        'cart_qty': len(cart),
        'product': str(product.product_name),
        'quantity': int(product.stock),
    })

    

def cart_remove(request, product_id):
    return render(request, 'cart_remove.html')

def cart_update(request):
    return render(request, 'cart_update.html')