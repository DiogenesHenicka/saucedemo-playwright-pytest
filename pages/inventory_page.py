"""Page Object da listagem de produtos."""
import re

from playwright.sync_api import expect

from pages.base_page import BasePage


def slugify(product_name: str) -> str:
    """Converte o nome do produto no sufixo usado nos data-test dos botões.
    Ex.: 'Sauce Labs Backpack' -> 'sauce-labs-backpack'."""
    return product_name.lower().replace(" ", "-")


class InventoryPage(BasePage):
    PATH = "/inventory.html"

    # Valores do <select> de ordenação do site
    SORT_OPTIONS = {
        "nome_az": "az",
        "nome_za": "za",
        "preco_menor_maior": "lohi",
        "preco_maior_menor": "hilo",
    }

    def __init__(self, page):
        super().__init__(page)
        self.title = page.get_by_test_id("title")
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.sort_select = page.get_by_test_id("product-sort-container")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.cart_link = page.get_by_test_id("shopping-cart-link")

    def should_be_loaded(self):
        expect(self.page).to_have_url(re.compile(r"/inventory\.html$"))
        expect(self.title).to_have_text("Products")

    # --- ações -------------------------------------------------------------
    def add_to_cart(self, product_name: str):
        self.page.get_by_test_id(f"add-to-cart-{slugify(product_name)}").click()

    def remove_from_cart(self, product_name: str):
        self.page.get_by_test_id(f"remove-{slugify(product_name)}").click()

    def sort_by(self, option_key: str):
        self.sort_select.select_option(self.SORT_OPTIONS[option_key])

    def go_to_cart(self):
        self.cart_link.click()

    # --- leitura -----------------------------------------------------------
    def get_names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def get_prices(self) -> list[float]:
        # "$29.99" -> 29.99
        return [float(p.replace("$", "")) for p in self.item_prices.all_inner_texts()]

    # --- validações --------------------------------------------------------
    def should_have_cart_count(self, count: int):
        if count == 0:
            # Sem itens, o badge some da tela
            expect(self.cart_badge).to_be_hidden()
        else:
            expect(self.cart_badge).to_have_text(str(count))

    def should_show_remove_button(self, product_name: str):
        expect(self.page.get_by_test_id(f"remove-{slugify(product_name)}")).to_be_visible()
