
# Valid input data for Text Box form

VALID_TEXTBOX_DATA = {
    "full_name": "John Doe",
    "email": "john@example.com",
    "current_address": "123 Main Street",
    "permanent_address": "ABC Colony"
}

# Invalid input data for negative testing

INVALID_TEXTBOX_DATA = {
    "full_name": "John Doe",
    "email": "johnexample.com",   # invalid email (missing @)
    "current_address": "123 Main Street",
    "permanent_address": "ABC Colony"
}
