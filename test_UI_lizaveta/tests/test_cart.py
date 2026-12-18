def test_empty_cart_message(cart_page):
    cart_page.open_page()
    cart_page.check_empty_cart_text('Your cart is empty!')


def test_checkout_steps(cart_page):
    cart_page.open_page()
    cart_page.check_step_names(['Review Order', 'Shipping', 'Payment'])


def test_added_product_is_in_cart(product_page, cart_page):
    product_page.open_page()
    product_page.set_quantity('3')
    product_page.add_to_cart()
    product_page.check_cart_badge('3')
    cart_page.open_page()
    cart_page.check_product_names(['Office Design Software'])
    cart_page.check_first_product_quantity('3')
