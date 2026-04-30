from pages.base_page import BasePage
import pytest
from pages.alerts_page import AlertsPage


@pytest.mark.smoke
@pytest.mark.regression
def test_simple_alert(driver):
    alerts_page = AlertsPage(driver)
    alerts_page.open()

    alerts_page.click_alert_button()

    alert_text = alerts_page.get_alert_text()
    assert alert_text == "You clicked a button"

    alerts_page.accept_alert()


@pytest.mark.regression

def test_delayed_alert(driver):
    alerts_page = AlertsPage(driver)
    alerts_page.open()

    alerts_page.click_time_alert()

    alert_text = alerts_page.get_alert_text()
    assert "This alert appeared after" in alert_text

    alerts_page.accept_alert()


@pytest.mark.regression
def test_confirm_alert_accept(driver):
    alerts_page = AlertsPage(driver)
    alerts_page.open()

    alerts_page.click_confirm_alert()

    alert_text = alerts_page.get_alert_text()
    assert "Do you confirm action?" in alert_text

    alerts_page.accept_alert()


@pytest.mark.regression
def test_prompt_alert(driver):
    alerts_page = AlertsPage(driver)
    alerts_page.open()

    alerts_page.click_prompt_alert()

    input_text = "Debasis"
    alerts_page.send_text_to_alert(input_text)
