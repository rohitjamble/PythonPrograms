
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME =  "//input[@id='email']"
    PASSWORD =  "//input[@id='password']"
    LOGIN_BTN = "//a[@id='login-btn']"

    def __init__(self,page):
        super().__init__(page)

    def login_field(self,username,password):
            self.enter_user_cred(self.USERNAME, username)
            self.enter_user_cred(self.PASSWORD, password)
            self.click_element(self.LOGIN_BTN)