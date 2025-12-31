from home.models import Product


class Cart():
    def __init__(self, request):
        self.session = request.session
        #get request 
        self.request = request

        #get the current session key if it exists
        cart = self.session.get('session_key')
        #if the user is new, no session key exists!! Create one!
        if 'session_key' not in request.session:
            cart = self.session['session_key'] = {} 

        #makin the cart available in all pagesof site
        self.cart = cart

    def add(self, product,quantity):
        product_id = str(product.id)
        product_quantity = str(quantity)
        #logic to add product to cart
        if product_id  in self.cart:
            pass
        else:
            # self.cart[product_id] = {'quantity': 1, 'price': str(product.price), 'name': product.name}
            self.cart[product_id] =int(product_quantity)
        self.session.modified = True

    def __len__(self):
        return len(self.cart)

    def get_items(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart_items = []     
        for product in products:
            cart_items.append({
                'product': product,
                'quantity': self.cart[str(product.id)]
            })
        return cart_items

