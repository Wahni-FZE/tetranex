from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def execute():
    create_custom_fields(
        {
            "Quotation": [
                {
                    "fieldname": "validity",
                    "label": "Validity",
                    "fieldtype": "Data",
                    "insert_after": "valid_till",
                    "allow_on_submit": 1,
                },
            ],
        }
    )
