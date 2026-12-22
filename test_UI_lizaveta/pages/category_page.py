import re
from playwright.sync_api import expect
from test_UI_lizaveta.pages.base_page import BasePage


class DeskCategoryPage(BasePage):
    page_url = 'shop/category/desks-1'

    breadcrumb_items = '#products_grid .breadcrumb-item'
    product_titles = '.o_wsale_products_item_title'
    product_prices = '.oe_product .oe_currency_value'
    sort_dropdown = '.o_sortby_dropdown .dropdown-toggle'
    sort_price_low_to_high = '.o_sortby_dropdown a[href*="order=list_price+asc"]'

    def check_breadcrumb_last(self, text):
        expect(self.find(self.breadcrumb_items).last).to_have_text(text)

    def check_product_is_listed(self, name):
        expect(self.find(self.product_titles).filter(has_text=name)).to_have_count(1)

    def sort_by_price_low_to_high(self):
        self.find(self.sort_dropdown).click()
        self.find(self.sort_price_low_to_high).click()
        expect(self.page).to_have_url(re.compile('list_price'))

    def get_product_prices(self):
        texts = self.find(self.product_prices).all_inner_texts()
        return [float(text.replace(',', '')) for text in texts]

    def check_prices_sorted_low_to_high(self):
        prices = self.get_product_prices()
        assert prices == sorted(prices), f'Prices are not sorted low to high: {prices}'
