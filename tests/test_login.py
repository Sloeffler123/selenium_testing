import pytest

@pytest.mark.parametrize("username", ["standard_user", "performance_glitch_user"])
def test_login_success(login_page, inventory_page, username):
    login_page.login(username, "secret_sauce")
    assert inventory_page.url_text() == True

@pytest.mark.parametrize("username", ["locked_out_user", "user"])
def test_login_fail(login_page, username):
    login_page.login(username, "secret_sauce")
    assert login_page.error_text() == True