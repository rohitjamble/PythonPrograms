from pages.base_page import BasePage

class DashboardPage(BasePage):
        ICON = "(//div[contains(@class,'account-box-toggler')])[1]"
        LOGOUT =  "(//p[text()='Sign Out'])[1]"

        def __init__(self, page):
            super().__init__(page)

        def logout_field(self):
            self.click_element(self.ICON)
            self.wait_for_element(self.LOGOUT)
            self.click_element(self.LOGOUT)

