from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class AlertsPage(BasePage):
    ALERT_BUTTON = (By.ID, "alertButton")
    TIME_ALERT_BUTTON = (By.ID, "timerAlertButton")
    CONFIRM_ALERT_BUTTON = (By.ID, "confirmButton")
    PROMPT_ALERT_BUTTON = (By.ID, "promtButton")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get("https://demoqa.com/alerts")

    def _click_button(self, locator):
        button = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        self.driver.execute_script("arguments[0].click();", button)

    def click_alert_button(self):
        self._click_button(self.ALERT_BUTTON)

    def click_time_alert(self):
        self._click_button(self.TIME_ALERT_BUTTON)

    def click_confirm_alert(self):
        self._click_button(self.CONFIRM_ALERT_BUTTON)

    def click_prompt_alert(self):
        self._click_button(self.PROMPT_ALERT_BUTTON)

    def wait_for_alert(self, timeout = 10):
        WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
        return self.driver.switch_to.alert

    def accept_alert(self):
        self.wait_for_alert().accept()

    def dismiss_alert(self):
        self.wait_for_alert().dismiss()

    def send_text_to_alert(self, text):
        alert = self.wait_for_alert()
        alert.send_keys(text)
        alert.accept()

    def get_alert_text(self):
        return self.wait_for_alert().text
