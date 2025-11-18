from pageObject.Homepage import HomePage
from pageObject.SearchProduct import SearchResultsPage
from pageObject.productPage import ProductPage
from pageObject.cartPage import CartPage

def test_search_and_add_to_cart(driver):


    base_url = "https://www.automationexercise.com/"
    product_name = "Tshirt"


    home = HomePage(driver)
    results = SearchResultsPage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    home.open(base_url)
    home.search_product(product_name)

    search_items = results.get_results()


    assert len(search_items) > 0, "Search returned NO results!"

    results.open_first_product()

    selected_name = product.get_product_name()
    selected_price = product.get_product_price()

    product.add_to_cart()

    cart.open_cart()

    cart_name = cart.get_cart_item_name()
    cart_price = cart.get_cart_item_price()
    cart_total = cart.get_cart_total()


    assert cart_name == selected_name, "Cart does not contain correct product name"
    assert cart_price == selected_price, "Cart price is incorrect"
    assert cart_total == selected_price, "Cart total is incorrect"
