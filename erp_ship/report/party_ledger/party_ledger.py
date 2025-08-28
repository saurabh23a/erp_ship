import frappe

def execute(filters=None):
    columns = [
        {"label": "Date", "fieldname": "posting_date", "fieldtype": "Date", "width": 100},
        {"label": "Party", "fieldname": "party", "fieldtype": "Link", "options": "Party", "width": 180},
        {"label": "Debit", "fieldname": "debit", "fieldtype": "Currency", "width": 120},
        {"label": "Credit", "fieldname": "credit", "fieldtype": "Currency", "width": 120},
        {"label": "Balance", "fieldname": "balance", "fieldtype": "Currency", "width": 140}
    ]

    data = []
    balance = 0

    # Simple SQL over our GL table
    gl_entries = frappe.db.sql("""
        SELECT posting_date, party, debit, credit
        FROM `tabGL Entry`
        WHERE party IS NOT NULL
        ORDER BY posting_date ASC
    """, as_dict=True)

    for row in gl_entries:
        balance += (row.debit or 0) - (row.credit or 0)
        data.append({
            "posting_date": row.posting_date,
            "party": row.party,
            "debit": row.debit,
            "credit": row.credit,
            "balance": balance
        })

    return columns, data
