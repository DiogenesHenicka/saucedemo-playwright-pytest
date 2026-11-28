"""Cenários do carrinho de compras."""
import pytest

from data import load_json

PRODUCTS = load_json("products.json")["products"]


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize(
    "selected",
    [PRODUCTS[:1], PRODUCTS[:3], PRODUCTS],
    ids=["1_item", "3_itens", "todos_itens"],
)
def test_carrinho_contem_itens_adicionados(inventory_page, cart_page, selected):
    for product in selected:
        inventory_page.add_to_cart(product)
    inventory_page.go_to_cart()
    cart_page.should_be_loaded()
    cart_page.should_contain_exactly(selected)


@pytest.mark.regression
def test_remover_item_no_carrinho(inventory_page, cart_page):
    inventory_page.add_to_cart(PRODUCTS[0])
    inventory_page.add_to_cart(PRODUCTS[1])
    inventory_page.go_to_cart()

    cart_page.remove(PRODUCTS[0])
    cart_page.should_contain_exactly([PRODUCTS[1]])
    inventory_page.should_have_cart_count(1)

    cart_page.remove(PRODUCTS[1])
    cart_page.should_be_empty()
    inventory_page.should_have_cart_count(0)


@pytest.mark.regression
def test_continuar_comprando_mantem_itens(inventory_page, cart_page):
    inventory_page.add_to_cart(PRODUCTS[2])
    inventory_page.go_to_cart()
    cart_page.continue_shopping()
    inventory_page.should_be_loaded()
    inventory_page.should_have_cart_count(1)
