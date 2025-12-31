from .cart import Cart

#Create a context processor to make the cart available on all pages
def cart(request):
    # cart= Cart(request.session)
    #RETURN THE DEFAULT CART
    return {'cart': Cart(request)}
