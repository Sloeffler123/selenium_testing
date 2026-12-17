import pytest
import json
from pathlib import Path

PRODUCTS = json.loads((Path(__file__).parent.parent / "data" / "products.json").read_text())

def test_add_to_cart(inventory_page, login_page):
    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.traverse_carts() == True

def test_number_of_products(inventory_page, login_page):
    login_page.login("standard_user", "secret_sauce")
    assert len(inventory_page.traverse_products()) == 6

def test_inventory_product_info(login_page, inventory_page):
    expected = [
        PRODUCTS["sauce-backpack"],
        PRODUCTS["sauce-bike-light"],
        PRODUCTS["sauce-bolt-tshirt"],
        PRODUCTS["sauce-fleece-jacket"],
        PRODUCTS["sauce-onesie"],
        PRODUCTS["sauce-red-tshirt"]
    ]
    login_page.login("standard_user", "secret_sauce")

    assert inventory_page.check_text_in_products() == expected