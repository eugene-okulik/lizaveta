def test_breadcrumb_shows_desks(desks_page):
    desks_page.open_page()
    desks_page.check_breadcrumb_last('Desks')


def test_customizable_desk_is_listed(desks_page):
    desks_page.open_page()
    desks_page.check_product_is_listed('Customizable Desk')


def test_sort_by_price_low_to_high(desks_page):
    desks_page.open_page()
    desks_page.sort_by_price_low_to_high()
    prices = desks_page.get_product_prices()
    assert prices == sorted(prices)
