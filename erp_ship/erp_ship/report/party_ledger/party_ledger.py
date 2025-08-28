import frappe
from frappe.utils import flt

def execute(filters=None):
    filters = filters or {}
    party = filters.get("party")
    project = filters.get("project")  # <-- new
    from_date = filters.get("from_date")
    to_date = filters.get("to_date")

    columns = [
        {"label": "Date", "fieldname": "posting_date", "fieldtype": "Date", "width": 100},
        {"label": "Party", "fieldname": "party", "fieldtype": "Link", "options": "Party", "width": 180},
        {"label": "Debit", "fieldname": "debit", "fieldtype": "Currency", "width": 120},
        {"label": "Credit", "fieldname": "credit", "fieldtype": "Currency", "width": 120},
        {"label": "Balance", "fieldname": "balance", "fieldtype": "Currency", "width": 140},
        {"label": "Project", "fieldname": "project", "fieldtype": "Link", "options": "Project", "width": 180},
    ]

    conditions = ["party IS NOT NULL"]
    params = {}

    if party:
        conditions.append("party = %(party)s")
        params["party"] = party

    if project:
        conditions.append("project = %(project)s")
        params["project"] = project

    if from_date:
        conditions.append("posting_date >= %(from_date)s")
        params["from_date"] = from_date

    if to_date:
        conditions.append("posting_date <= %(to_date)s")
        params["to_date"] = to_date

    where_clause = " AND ".join(conditions) if conditions else "1=1"

    gl = frappe.db.sql(
        f"""
        SELECT posting_date, party, debit, credit, project
        FROM `tabGL Entry`
        WHERE {where_clause}
        ORDER BY posting_date ASC, name ASC
        """,
        params,
        as_dict=True,
    )

    data = []
    running = 0.0
    for row in gl:
        running += flt(row.get("debit")) - flt(row.get("credit"))
        data.append({
            "posting_date": row.get("posting_date"),
            "party": row.get("party"),
            "debit": row.get("debit"),
            "credit": row.get("credit"),
            "balance": running,
            "project": row.get("project"),
        })

    return columns, data
