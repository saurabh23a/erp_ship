import frappe
from frappe.utils import flt

def execute(filters=None):
    filters = filters or {}
    from_date = filters.get("from_date")
    to_date = filters.get("to_date")
    project = filters.get("project")

    columns = [
        {"label": "Currency", "fieldname": "currency", "fieldtype": "Data", "width": 120},
        {"label": "In (Debit)", "fieldname": "debit", "fieldtype": "Currency", "width": 140},
        {"label": "Out (Credit)", "fieldname": "credit", "fieldtype": "Currency", "width": 140},
        {"label": "Net (In - Out)", "fieldname": "net", "fieldtype": "Currency", "width": 160}
    ]

    conds, params = ["1=1"], {}

    if from_date:
        conds.append("posting_date >= %(from_date)s")
        params["from_date"] = from_date
    if to_date:
        conds.append("posting_date <= %(to_date)s")
        params["to_date"] = to_date
    if project:
        conds.append("project = %(project)s")
        params["project"] = project

    where_clause = " AND ".join(conds)

    rows = frappe.db.sql(f"""
        SELECT
            COALESCE(account_currency, 'INR') AS currency,
            COALESCE(SUM(debit), 0)  AS debit,
            COALESCE(SUM(credit), 0) AS credit
        FROM `tabGL Entry`
        WHERE {where_clause}
        GROUP BY account_currency
        ORDER BY account_currency
    """, params, as_dict=True)

    data = []
    for r in rows:
        data.append({
            "currency": r.get("currency"),
            "debit": flt(r.get("debit")),
            "credit": flt(r.get("credit")),
            "net": flt(r.get("debit")) - flt(r.get("credit")),
        })

    return columns, data
