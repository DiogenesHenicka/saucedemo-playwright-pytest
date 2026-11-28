"""Cenários de finalização de compra."""
import pytest

from data import load_json

PRODUCTS = load_json("products.json")["products"]
CHECKOUT = load_json("checkout.json")
CUSTOMER = CHECKOUT["customer"]
MISSING_FIELDS = CHECKOUT["missing_fields"]


@pytest.fixture
def checkout_with_items(inventory_page, cart_page, checkout_page):
    """Adiciona dois produtos e avança até a etapa de dados do cliente."""
    for product in PRODUCTS[:2]:
        inventory_page.add_to_cart(product)
    inventory_page.go_to_cart()
    cart_page.checkout()
    return checkout_page


@pytest.mark.smoke
@pytest.mark.regression
def test_checkout_completo_com_sucesso(checkout_with_items, inventory_page):
    checkout = checkout_with_items
    checkout.fill_customer_info(CUSTOMER["first_name"], CUSTOMER["last_name"], CUSTOMER["postal_code"])
    checkout.should_be_on_overview()
    checkout.finish()
    checkout.should_show_order_complete()
    # Após o pedido o carrinho deve ficar vazio
    inventory_page.should_have_cart_count(0)


@pytest.mark.regression
@pytest.mark.parametrize("case", MISSING_FIELDS, ids=[c["id"] for c in MISSING_FIELDS])
def test_campos_obrigatorios_do_checkout(checkout_with_items, case):
    checkout_with_items.fill_customer_info(case["first_name"], case["last_name"], case["postal_code"])
    checkout_with_items.should_show_error(case["error"])


@pytest.mark.regression
@pytest.mark.parametrize(
    "selected",
    [PRODUCTS[:1], PRODUCTS[:3], PRODUCTS],
    ids=["1_item", "3_itens", "todos_itens"],
)
def test_total_igual_subtotal_mais_imposto(inventory_page, cart_page, checkout_page, selected):
    for product in selected:
        inventory_page.add_to_cart(product)
    inventory_page.go_to_cart()
    cart_page.checkout()
    checkout_page.fill_customer_info(CUSTOMER["first_name"], CUSTOMER["last_name"], CUSTOMER["postal_code"])
    checkout_page.should_be_on_overview()

    subtotal = checkout_page.get_subtotal()
    tax = checkout_page.get_tax()
    total = checkout_page.get_total()

    # Subtotal exibido deve ser a soma dos preços dos itens
    assert subtotal == pytest.approx(sum(checkout_page.get_item_prices()))
    # Total = subtotal + imposto (approx evita erro de ponto flutuante)
    assert total == pytest.approx(round(subtotal + tax, 2))
