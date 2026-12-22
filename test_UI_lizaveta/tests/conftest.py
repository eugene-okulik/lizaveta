import pytest
from test_UI_lizaveta.pages.product_page import ProductPage
from test_UI_lizaveta.pages.category_page import DeskCategoryPage
from test_UI_lizaveta.pages.cart_page import CartPage


@pytest.fixture
def product_page(page):
    return ProductPage(page)


@pytest.fixture
def desks_page(page):
    return DeskCategoryPage(page)


@pytest.fixture
def cart_page(page):
    return CartPage(page)
