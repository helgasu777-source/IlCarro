from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

class LoginPage(BasePage):
    LOGIN_NAV_LINK = (By.CSS_SELECTOR,"[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR,"input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR,"input[name='password']")
    LOGIN_BTN = (By.XPATH,"//button[@type='submit']")
    SUCCESS_MESSAGE = (By.XPATH,"//h3[text()='You are logged in success']")
    SUCCESS_BTN = (By.XPATH,"//button[text()='OK']")
    SIGN_OUT_BTN = (By.XPATH,"//button[text()='Log out']")

    def open_login_form(self):
        #self.driver.find_element(*self.LOGIN_NAV_LINK).click()
        self.click(self.LOGIN_NAV_LINK)

    def fill_email(self,email):
        #self.driver.find_element(*self.EMAIL_INPUT).clear()
        #self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)
        self.fill(self.EMAIL_INPUT,email)


    def fill_password(self,password):
        #self.driver.find_element(*self.PASSWORD_INPUT).clear()
        #self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.fill(self.PASSWORD_INPUT,password)


    def submit_login(self):
        self.click(self.LOGIN_BTN)

    def click_ok_success_message(self):
        self.click(self.SUCCESS_MESSAGE)

    def submit_ok(self):
        self.click(self.SUCCESS_BTN)

    # def is_logged(self):
    #     try:
    #         self.driver.find_element(*self.SIGN_OUT_BTN)
    #         return True
    #     except NoSuchElementException:
    #         return False

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutError:
            return False