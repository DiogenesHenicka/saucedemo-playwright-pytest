"""Page Object da tela de login."""
from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/"

    def __init__(self, page):
        super().__init__(page)
        self.username_input = page.get_by_test_id("username")
        self.password_input = page.get_by_test_id("password")
        self.login_button = page.get_by_test_id("login-button")
        self.error_message = page.get_by_test_id("error")

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def should_show_error(self, message: str):
        # expect() aguarda automaticamente o elemento aparecer (sem sleep)
        expect(self.error_message).to_have_text(message)
