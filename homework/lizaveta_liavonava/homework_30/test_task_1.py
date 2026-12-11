from playwright.sync_api import Page, expect, Route

new_name = 'яблокофон 18 про'
products_API = '**/shop/api/digital-mat**'


def test_iphone_request(page: Page):

    def handler(route: Route):
        response = route.fetch()
        data = response.json()
        data['body']['digitalMat'][1]['familyTypes'][0]['productName'] = new_name
        route.fulfill(
            response=response,
            json=data
        )

    page.route(products_API, handler)
    page.goto('https://www.apple.com/shop/buy-iphone', wait_until='domcontentloaded')
    buy_button = page.get_by_role('heading', name='iPhone 18 Pro &')
    with page.expect_response(products_API):
        buy_button.hover()
    buy_button.click()
    popup = page.get_by_role('dialog')
    expect(popup).to_be_visible()
    title = popup.get_by_role('heading', name=new_name, exact=True)
    expect(title).to_have_text(new_name)
