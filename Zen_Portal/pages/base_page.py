from playwright.sync_api import TimeoutError

class BasePage:
    def __init__(self, page):
        self.page = page

    def enter_user_cred(self,locator,value):
        self.page.locator(locator).fill(value)

    def click_element(self,locator):
        self.page.locator(locator).click()


    def wait_for_element(self, locator):
        try:
            self.page.locator(locator).wait_for(state="visible", timeout=20000)
        except TimeoutError:
            print("Element was not visible within 20 seconds")
            raise

    #For validation purpose
    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()

    def is_enabled(self, locator):
        return self.page.locator(locator).is_enabled()