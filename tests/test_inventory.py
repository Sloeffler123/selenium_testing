import json
from pathlib import Path

PRODUCTS = json.loads((Path(__file__).parent.parent / "data" / "products.json").read_text())


def test_add_to_cart(inventory_page, login_page):
    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.traverse_carts() == True

def test_number_of_products(inventory_page, login_page):
    login_page.login("standard_user", "secret_sauce")
    assert len(inventory_page.get_products()) == 6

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

def test_sorted_alphabetically(login_page, inventory_page):
    login_page.login("standard_user", "secret_sauce")
    inventory_page.change_dropdown("az")
    a_z_lst = inventory_page.traverse_products("az")
    lst = sorted(a_z_lst)
    assert a_z_lst == lst

def test_reverse_sorted_products(login_page, inventory_page):
    login_page.login("standard_user", "secret_sauce")
    a_z_lst = inventory_page.traverse_products("az")
    reverse_list = a_z_lst[::-1]
    inventory_page.change_dropdown("za")
    z_a_lst = inventory_page.traverse_products("za")
    assert z_a_lst == reverse_list

def test_price_lohi(login_page, inventory_page):
    login_page.login("standard_user", "secret_sauce")
    current_price_lst = inventory_page.traverse_products("lohi")
    inventory_page.change_dropdown("lohi")
    lohi_price_lst = inventory_page.traverse_products("lohi")
    current_price_lst.sort()
    assert lohi_price_lst == current_price_lst

def test_price_hilo(login_page, inventory_page):
    login_page.login("standard_user", "secret_sauce")
    current_price_lst = inventory_page.traverse_products("hilo")
    inventory_page.change_dropdown("hilo")
    hilo_price_lst = inventory_page.traverse_products("hilo")
    current_price_lst.sort()
    current_price_lst.reverse()
    assert hilo_price_lst == current_price_lst