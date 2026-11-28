"""Page Object do checkout: dados do cliente, resumo e confirmação."""
import re

from playwright.sync_api import expect

from pages.base_page import BasePage


def _money(text: str) -> float:
    """Extrai o valor de textos como 'Item total: $39.98' -> 39.98."""
    return float(re.search(r"\$([\d.]+)", text).group(1))


class CheckoutPage(BasePage):
    PATH = "/checkout-step-one.html"

    def __init__(self, page):
        super().__init__(page)
        # Etapa 1 - informações do cliente
        self.first_name_input = page.get_by_test_id("firstName")
        self.last_name_input = page.get_by_test_id("lastName")
        self.postal_code_input = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.error_message = page.get_by_test_id("error")
        # Etapa 2 - resumo do pedido
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.subtotal_label = page.get_by_test_id("subtotal-label")
        self.tax_label = page.get_by_test_id("tax-label")
        self.total_label = page.get_by_test_id("total-label")
        self.finish_button = page.get_by_test_id("finish")
        # Etapa 3 - confirmação
        self.complete_header = page.get_by_test_id("complete-header")

    # --- etapa 1 -----------------------------------------------------------
    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def should_show_error(self, message: str):
        expect(self.error_message).to_have_text(message)

    # --- etapa 2 -----------------------------------------------------------
    def should_be_on_overview(self):
        expect(self.page).to_have_url(re.compile(r"/checkout-step-two\.html$"))

    def get_item_prices(self) -> list[float]:
        return [_money(p) for p in self.item_prices.all_inner_texts()]

    def get_subtotal(self) -> float:
        return _money(self.subtotal_label.inner_text())

    def get_tax(self) -> float:
        return _money(self.tax_label.inner_text())

    def get_total(self) -> float:
        return _money(self.total_label.inner_text())

    def finish(self):
        self.finish_button.click()

    # --- etapa 3 -----------------------------------------------------------
    def should_show_order_complete(self):
        expect(self.page).to_have_url(re.compile(r"/checkout-complete\.html$"))
        expect(self.complete_header).to_have_text("Thank you for your order!")
