"""Cenários de autenticação."""
import pytest

from data import load_json
from pages.inventory_page import InventoryPage

# Casos negativos vindos do JSON alimentam a parametrização (data-driven)
INVALID_LOGINS = load_json("users.json")["invalid_logins"]


@pytest.mark.smoke
@pytest.mark.regression
def test_login_valido_redireciona_para_produtos(login_page, users):
    valid = users["valid"]
    login_page.login(valid["username"], valid["password"])
    InventoryPage(login_page.page).should_be_loaded()


@pytest.mark.regression
@pytest.mark.parametrize("case", INVALID_LOGINS, ids=[c["id"] for c in INVALID_LOGINS])
def test_login_invalido_exibe_mensagem_de_erro(login_page, case):
    login_page.login(case["username"], case["password"])
    login_page.should_show_error(case["error"])
