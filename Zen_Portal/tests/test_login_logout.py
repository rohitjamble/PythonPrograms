from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def test_valid_login(page):
    login = LoginPage(page)
    # Replace with valid test credentials before execution
    login.login("dummy@gmail.com", "Dummy@123")
    dashboard = DashboardPage(page)
    dashboard.logout_field()

def test_invalid_login(page):
    login = LoginPage(page)
    login.login_field("rohitjamble12gmail.com", "Houseoffame2026")

def test_input_box_validation(page):
    login = LoginPage(page)
    assert login.is_visible(login.USERNAME)
    assert login.is_enabled(login.USERNAME)
    assert login.is_visible(login.PASSWORD)
    assert login.is_enabled(login.PASSWORD)


def test_submit_button(page):
    login = LoginPage(page)
    assert login.is_visible(login.LOGIN_BTN)
    assert login.is_enabled(login.LOGIN_BTN)



def test_logout_functionality(page):
    login = LoginPage(page)
    # Replace with valid test credentials before execution
    login.login("dummy@gmail.com", "Dummy@123")
    dashboard = DashboardPage(page)
    dashboard.logout_field()

    assert "HCL GUVI | Learn Coding in Your Native Language Online" in page.title()
