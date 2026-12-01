from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def execute():
    create_custom_fields(
        {
            "Bank Account": [
                {
                    "fieldname": "swift_code",
                    "label": "Swift Code",
                    "fieldtype": "Data",
                    "insert_after": "iban",
                },
            ],
        }
    )
