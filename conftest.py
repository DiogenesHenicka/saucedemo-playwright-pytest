"""Fixtures e hooks compartilhados por toda a suíte."""
import base64

import pytest
from playwright.sync_api import Page, Playwright

from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from data import load_json


@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright: Playwright):
    # O SauceDemo usa o atributo data-test (e não data-testid);
    # assim get_by_test_id() passa a usar seletores estáveis do site.
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    # Viewport e vídeo em HD (o padrão do vídeo é 800x450, pequeno para demonstração).
    # O vídeo só é gravado quando se usa --video on / retain-on-failure.
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "record_video_size": {"width": 1280, "height": 720},
    }


@pytest.fixture(scope="session")
def users():
    return load_json("users.json")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login = LoginPage(page)
    login.open()
    return login


@pytest.fixture
def inventory_page(login_page: LoginPage, users) -> InventoryPage:
    """Entrega a página de produtos já autenticada com o usuário padrão.
    Cada teste recebe um contexto de browser novo, então são independentes."""
    valid = users["valid"]
    login_page.login(valid["username"], valid["password"])
    inventory = InventoryPage(login_page.page)
    inventory.should_be_loaded()
    return inventory


@pytest.fixture
def cart_page(inventory_page: InventoryPage) -> CartPage:
    return CartPage(inventory_page.page)


@pytest.fixture
def checkout_page(inventory_page: InventoryPage) -> CheckoutPage:
    return CheckoutPage(inventory_page.page)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Em caso de falha, anexa um screenshot ao relatório pytest-html.
    (O trace .zip é salvo pelo pytest-playwright em test-results/.)"""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("page")
    pytest_html = item.config.pluginmanager.getplugin("html")
    if page is None or pytest_html is None:
        return
    try:
        png = page.screenshot(full_page=True)
    except Exception:
        return  # página já fechada: não há o que capturar
    extras = getattr(report, "extras", [])
    extras.append(pytest_html.extras.png(base64.b64encode(png).decode(), "Screenshot da falha"))
    report.extras = extras


def pytest_html_report_title(report):
    report.title = "SauceDemo - Relatório de Testes Automatizados"
