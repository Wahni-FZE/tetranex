import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

DOCTYPES = (
    "Quotation",
    "Sales Order",
    "Purchase Order",
    "Purchase Receipt",
    "Purchase Invoice",
    "Delivery Note",
    "Sales Invoice",
)


def execute():
    field = {
        "fieldname": "tracking_no",
        "label": "Tracking No",
        "fieldtype": "Data",
        "insert_after": "company",
        "read_only": 1,
        "in_standard_filter": 1,
        "search_index": 1,
    }
    create_custom_fields({dt: [field.copy()] for dt in DOCTYPES})

    # backfill existing quotations
    frappe.db.sql(
        "update `tabQuotation` set tracking_no = name where ifnull(tracking_no, '') = ''"
    )
