import pytest
import allure
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from utils.yaml_util import read_yaml

data=read_yaml("data/user.yaml")
user_list=data["checkout_users"]
@allure.epic("Saucedemo电商系统")
@allure.feature("Saucedemo电商项目")
@allure.story("下单结算模块")
@allure.title("参数化-正常用户完成下单流程")
@pytest.mark.parametrize("user",user_list)
def test_buy(login,user):
    driver=login
    with allure.step("步骤1：把商品加入购物车"):
        inventory_page=InventoryPage(driver)
        inventory_page.inventory_page()
    checkout_page=CheckoutPage(driver)
    firstname=user["first_name"]
    lastname=user["last_name"]
    zipcode=user["zip_code"]
    checkout_page.checkout(firstname,lastname,zipcode)
    text=checkout_page.checkout_assert()
    assert text=="Thank you for your order!" , "下单失败"
    print("购买商品用例执行成功")