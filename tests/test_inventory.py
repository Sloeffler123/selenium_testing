
def test_add_to_cart(inventory_page, login_page):
    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.traverse_carts() == True

def test_number_of_products(inventory_page, login_page):
    login_page.login("standard_user", "secret_sauce")
    assert len(inventory_page.traverse_products()) == 6
