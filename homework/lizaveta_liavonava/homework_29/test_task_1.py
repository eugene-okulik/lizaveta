import re

from playwright.sync_api import Page, expect, Dialog


def handle_alert(alert: Dialog):
    alert.accept()


def test_alert(page: Page):
    page.goto('https://www.qa-practice.com/elements/alert/confirm')
    page.on('dialog', handle_alert)
    click_button = page.get_by_role('link', name='Click')
    click_button.click()
    result = page.locator('#result')
    expect(result).to_have_text(re.compile('Ok'))
