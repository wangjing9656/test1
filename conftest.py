import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
import os
from datetime import datetime
@pytest.fixture(scope="session")
def driver():
    service = Service(r"E:\Python\chromedriver.exe")
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def login(driver):
    login_page = LoginPage(driver)
    login_page.login("standard_user","secret_sauce")
    yield driver

#失败用例自动截图
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report = outcome.get_result()
    # 用例执行阶段失败
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # 创建截图目录
            screenshot_dir = "screenshots"
            if not os.path.exists(screenshot_dir):
                os.makedirs(screenshot_dir)
            # 时间戳
            time_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            # 文件名
            file_name = f"{item.name}_{time_str}.png"
            file_path = os.path.join(screenshot_dir, file_name)
            # 截图
            driver.save_screenshot(file_path)
            print(f"\n截图已保存: {file_path}")
            # 把截图塞进allure报告
            png_data = driver.get_screenshot_as_png()
            allure.attach(
                png_data,
                name="失败截图",
                attachment_type=allure.attachment_type.PNG
            )