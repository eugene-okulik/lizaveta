from playwright.sync_api import Page, expect


def test_red_button(page: Page):
    page.goto('https://demoqa.com/dynamic-properties')
    color_change_button = page.locator('#colorChange')
    expect(color_change_button).to_have_css('color', 'rgb(220, 53, 69)', timeout=10000)
    color_change_button.click()
