from playwright.sync_api import expect
from test_UI_lizaveta.pages.base_page import BasePage


class ProductPage(BasePage):
    page_url = 'shop/furn-9999-office-design-software-7?category=9'

    title = 'h1'
    price = '.product_price .oe_price'
    quantity_input = 'input[name="add_qty"]'
    plus_button = 'a[title="Add one"]'
    add_to_cart_button = '#add_to_cart'
    cart_badge = '.my_cart_quantity'
    shop_widget_ready = '**/website_sale/get_combination_info'

    def open_page(self):
        # Odoo starts the product widget late; before this request "+" and "Add to cart" do nothing
        with self.page.expect_response(self.shop_widget_ready):
            super().open_page()

    def check_title(self, text):
        expect(self.find(self.title)).to_have_text(text)

    def check_price(self, text):
        expect(self.find(self.price)).to_have_text(text)

    def click_plus(self):
        self.find(self.plus_button).click()

    def check_quantity(self, value):
        expect(self.find(self.quantity_input)).to_have_value(value)

    def set_quantity(self, value):
        self.find(self.quantity_input).fill(value)

    def add_to_cart(self):
        self.find(self.add_to_cart_button).click()

    def check_cart_badge(self, value):
        expect(self.find(self.cart_badge).first).to_have_text(value)
