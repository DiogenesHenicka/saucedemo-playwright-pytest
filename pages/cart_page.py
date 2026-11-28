"""Page Object do carrinho de compras."""
import re

from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.inventory_page import slugify


class CartPage(BasePage):
    PATH = "/cart.html"

    def __init__(self, page):
        super().__init__(page)
        self.title = page.get_by_test_id("title")
        self.items = page.get_by_test_id("inventory-item")
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.checkout_button = page.get_by_test_id("checkout")
        self.continue_shopping_button = page.get_by_test_id("continue-shopping")

    def should_be_loaded(self):
        expect(self.page).to_have_url(re.compile(r"/cart\.html$"))
        expect(self.title).to_have_text("Your Cart")

    def remove(self, product_name: str):
        self.page.get_by_test_id(f"remove-{slugify(product_name)}").click()

    def checkout(self):
        self.checkout_button.click()

    def continue_shopping(self):
        self.continue_shopping_button.click()

    def should_contain_exactly(self, product_names: list[str]):
        # to_have_text com lista valida quantidade e conteúdo, na ordem de inclusão
        expect(self.item_names).to_have_text(product_names)

    def should_be_empty(self):
        expect(self.items).to_have_count(0)
