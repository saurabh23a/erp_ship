/* eslint-disable */
frappe.query_reports["Party Ledger"] = {
  "filters": [
    {
      "fieldname": "party",
      "label": "Party",
      "fieldtype": "Link",
      "options": "Party",
      "reqd": 0
    },
    {
      "fieldname": "project",
      "label": "Container (Project)",
      "fieldtype": "Link",
      "options": "Project",
      "reqd": 0
    },
    {
      "fieldname": "from_date",
      "label": "From Date",
      "fieldtype": "Date",
      "default": frappe.datetime.add_months(frappe.datetime.get_today(), -1)
    },
    {
      "fieldname": "to_date",
      "label": "To Date",
      "fieldtype": "Date",
      "default": frappe.datetime.get_today()
    }
  ]
};
