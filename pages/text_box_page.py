from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
class TextBoxPage(BasePage):
    # Input fields
    FULLNAME_INPUT = (By.ID, "userName")
    EMAIL_INPUT = (By.ID, "userEmail")
    CURRENT_ADDRESS_INPUT = (By.ID, "currentAddress")
    PERMANENT_ADDRESS_INPUT = (By.ID, "permanentAddress")
    SUBMIT_BUTTON_LOCATOR = (By.ID, "submit")

    # Output section
    OUTPUT_BOX = (By.ID, "output")
    OUTPUT_NAME = (By.ID, "name")
    OUTPUT_EMAIL = (By.ID, "email")

    OUTPUT_CURRENT_ADDRESS = (
        By.CSS_SELECTOR, "#output #currentAddress"
    )
    OUTPUT_PERMANENT_ADDRESS = (
        By.CSS_SELECTOR, "#output #permanentAddress"
    )

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get("https://demoqa.com/text-box")

    def enter_user_details(self, fullname, email, current_address, permanent_address):
        self.enter_text(self.FULLNAME_INPUT, fullname)
        self.enter_text(self.EMAIL_INPUT, email)
        self.enter_text(self.CURRENT_ADDRESS_INPUT, current_address)
        self.enter_text(self.PERMANENT_ADDRESS_INPUT, permanent_address)

    def submit_form(self):
        submit_button = self.wait.until(
            EC.presence_of_element_located(self.SUBMIT_BUTTON_LOCATOR)
        )

        # Scroll the button into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", submit_button
        )

        # Click the button

        self.driver.execute_script(
            "arguments[0].click();", submit_button)

    def is_output_displayed(self):
        return self.is_element_visible(self.OUTPUT_BOX)

    def get_name_output(self):
        return self.get_text(self.OUTPUT_NAME)

    def get_email_output(self):
        return self.get_text(self.OUTPUT_EMAIL)

    def get_current_address_output(self):
        return self.get_text(self.OUTPUT_CURRENT_ADDRESS)

    def get_permanent_address_output(self):
        return self.get_text(self.OUTPUT_PERMANENT_ADDRESS)
