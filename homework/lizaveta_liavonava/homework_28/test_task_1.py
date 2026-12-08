from playwright.sync_api import Page


def test_login(page: Page):
    page.goto('https://the-internet.herokuapp.com/')
    form_auth_link = page.get_by_role('link', name='Form Authentication')
    form_auth_link.click()
    username_field = page.get_by_role('textbox', name='Username')
    username_field.fill('username')
    password_field = page.get_by_role('textbox', name='Password')
    password_field.fill('password')
    login_button = page.get_by_role('button', name='Login')
    login_button.click()
