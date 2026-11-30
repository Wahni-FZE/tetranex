from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def execute():
    create_custom_fields(
        {
            "Sales Order": [
                {
                    "fieldname": "bank_account",
                    "label": "Bank",
                    "fieldtype": "Link",
                    "options": "Bank Account",
                    "insert_after": "delivery_date",
                    "allow_on_submit": 1,
                },
            ],
            "Sales Invoice": [
                {
                    "fieldname": "bank_account",
                    "label": "Bank",
                    "fieldtype": "Link",
                    "options": "Bank Account",
                    "insert_after": "customer_rfq",
                    "allow_on_submit": 1,
                },
            ],
        }
    )
