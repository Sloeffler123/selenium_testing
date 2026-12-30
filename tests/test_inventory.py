import json
from pathlib import Path

PRODUCTS = json.loads((Path(__file__).parent.parent / "data" / "products.json").read_text())


def test_add_to_cart(login_standard_user):
    assert login_standard_user.traverse_carts()

def test_number_of_products(login_standard_user):
    
    assert len(login_standard_user.get_products()) == 6

def test_inventory_product_info(login_standard_user):
    expected = [
        PRODUCTS["sauce-backpack"],
        PRODUCTS["sauce-bike-light"],
        PRODUCTS["sauce-bolt-tshirt"],
        PRODUCTS["sauce-fleece-jacket"],
        PRODUCTS["sauce-onesie"],
        PRODUCTS["sauce-red-tshirt"]
    ]
    assert login_standard_user.check_text_in_products() == expected

def test_sorted_alphabetically(login_standard_user, inventory_page):
    login_standard_user.change_dropdown("az")
    a_z_lst = inventory_page.traverse_products("az")
    lst = sorted(a_z_lst)
    assert a_z_lst == lst

def test_reverse_sorted_products(login_standard_user, inventory_page):
    a_z_lst = login_standard_user.traverse_products("az")
    reverse_list = a_z_lst[::-1]
    inventory_page.change_dropdown("za")
    z_a_lst = inventory_page.traverse_products("za")
    assert z_a_lst == reverse_list

def test_price_lohi(login_standard_user, inventory_page):
    current_price_lst = login_standard_user.traverse_products("lohi")
    inventory_page.change_dropdown("lohi")
    lohi_price_lst = inventory_page.traverse_products("lohi")
    current_price_lst.sort()
    assert lohi_price_lst == current_price_lst

def test_price_hilo(login_standard_user, inventory_page):
    current_price_lst = login_standard_user.traverse_products("hilo")
    inventory_page.change_dropdown("hilo")
    hilo_price_lst = inventory_page.traverse_products("hilo")
    current_price_lst.sort()
    current_price_lst.reverse()
    assert hilo_price_lst == current_price_lst