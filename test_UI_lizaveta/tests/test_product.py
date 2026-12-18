def test_product_title_and_price(product_page):
    product_page.open_page()
    product_page.check_title('Office Design Software')
    product_page.check_price('$ 280.00')


def test_plus_button_increases_quantity(product_page):
    product_page.open_page()
    product_page.click_plus()
    product_page.check_quantity('2')


def test_add_to_cart_updates_badge(product_page):
    product_page.open_page()
    product_page.add_to_cart()
    product_page.check_cart_badge('1')
