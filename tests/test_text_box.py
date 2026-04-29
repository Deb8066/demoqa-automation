
import pytest

from pages.text_box_page import TextBoxPage
from testdata.demoqa_data import VALID_TEXTBOX_DATA, INVALID_TEXTBOX_DATA

@pytest.mark.smoke
@pytest.mark.regression
def test_text_box_with_valid_data(driver):
    text_box_page = TextBoxPage(driver)
    text_box_page.open()

    data = VALID_TEXTBOX_DATA

    text_box_page.enter_user_details(
        data["full_name"],
        data["email"],
        data["current_address"],
        data["permanent_address"]
    )

    text_box_page.submit_form()

    # Assertions
    assert text_box_page.is_output_displayed()
    assert data["full_name"] in text_box_page.get_name_output()
    assert data["email"] in text_box_page.get_email_output()
    assert data["current_address"] in text_box_page.get_current_address_output()
    assert data["permanent_address"] in text_box_page.get_permanent_address_output()



@pytest.mark.regression

def test_text_box_with_invalid_email(driver):
    text_box_page = TextBoxPage(driver)
    text_box_page.open()

    data = INVALID_TEXTBOX_DATA

    text_box_page.enter_user_details(
        data["full_name"],
        data["email"],
        data["current_address"],
        data["permanent_address"]
    )

    text_box_page.submit_form()

    # Output should NOT be displayed for invalid email
    assert not text_box_page.is_output_displayed()
