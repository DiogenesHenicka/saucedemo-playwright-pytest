"""Cenários da listagem de produtos: carrinho e ordenação."""
import pytest

from data import load_json

PRODUCTS = load_json("products.json")["products"]


@pytest.mark.smoke
@pytest.mark.regression
def test_adicionar_produto_atualiza_contador(inventory_page):
    inventory_page.add_to_cart(PRODUCTS[0])
    inventory_page.should_have_cart_count(1)
    inventory_page.should_show_remove_button(PRODUCTS[0])


@pytest.mark.regression
@pytest.mark.parametrize("quantity", [1, 3, 6])
def test_contador_reflete_quantidade_adicionada(inventory_page, quantity):
    for product in PRODUCTS[:quantity]:
        inventory_page.add_to_cart(product)
    inventory_page.should_have_cart_count(quantity)


@pytest.mark.regression
def test_remover_produto_decrementa_contador(inventory_page):
    inventory_page.add_to_cart(PRODUCTS[0])
    inventory_page.add_to_cart(PRODUCTS[1])
    inventory_page.remove_from_cart(PRODUCTS[0])
    inventory_page.should_have_cart_count(1)
    inventory_page.remove_from_cart(PRODUCTS[1])
    inventory_page.should_have_cart_count(0)


@pytest.mark.regression
@pytest.mark.parametrize(
    "option, reverse",
    [("nome_az", False), ("nome_za", True)],
    ids=["nome_A-Z", "nome_Z-A"],
)
def test_ordenacao_por_nome(inventory_page, option, reverse):
    inventory_page.sort_by(option)
    names = inventory_page.get_names()
    assert names == sorted(names, reverse=reverse)


@pytest.mark.regression
@pytest.mark.parametrize(
    "option, reverse",
    [("preco_menor_maior", False), ("preco_maior_menor", True)],
    ids=["preco_crescente", "preco_decrescente"],
)
def test_ordenacao_por_preco(inventory_page, option, reverse):
    inventory_page.sort_by(option)
    prices = inventory_page.get_prices()
    assert prices == sorted(prices, reverse=reverse)
