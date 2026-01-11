from .models import Cart


def cart(request):
    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    try:
        cart_obj = Cart.objects.get(session_key=session_key)
    except Cart.DoesNotExist:
        cart_obj = None
    return {'cart': cart_obj}
