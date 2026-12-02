from .pages import LoginPage, ProductsPage
from .steps import LoginSteps

def test_valid_login_opens_products(mobile_browser):
    form = LoginPage(mobile_browser)
    steps = LoginSteps(form)
    steps.sign_in("standard_user", "secret_sauce")

    products = ProductsPage(mobile_browser)
    assert products.title_text() == "Products"

def test_invalid_login(mobile_browser):
    form = LoginPage(mobile_browser)
    steps = LoginSteps(form)
    steps.sign_in("wrong_user", "secret_sauce")

    expected = 'Epic sadface: Username and password do not match any user in this service'
    assert form.error_text() == expected
    assert mobile_browser.current_url == LoginPage.URL