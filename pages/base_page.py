"""Classe base com o que é comum a todas as páginas."""
from playwright.sync_api import Page


class BasePage:
    PATH = "/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        # O base_url vem do pytest.ini, então basta o caminho relativo
        self.page.goto(self.PATH)
        return self
