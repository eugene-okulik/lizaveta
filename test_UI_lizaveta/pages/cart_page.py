from playwright.sync_api import expect
from test_UI_lizaveta.pages.base_page import BasePage


class CartPage(BasePage):
    page_url = 'shop/cart'

    empty_cart_alert = '.js_cart_lines.alert'
    wizard_steps = '.o_wizard_steplabel'
    product_names = '#cart_products h6'
    product_quantity = '#cart_products input.quantity'

    def check_empty_cart_text(self, text):
        expect(self.find(self.empty_cart_alert)).to_have_text(text)

    def check_step_names(self, names):
        expect(self.find(self.wizard_steps)).to_have_text(names)

    def check_product_names(self, names):
        expect(self.find(self.product_names)).to_have_text(names)

    def check_first_product_quantity(self, value):
        expect(self.find(self.product_quantity).first).to_have_value(value)
