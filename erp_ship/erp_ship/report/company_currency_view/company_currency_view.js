/* eslint-disable */
frappe.query_reports["Company Currency View"] = {
  "filters": [
    {
      "fieldname": "project",
      "label": "Container (Project)",
      "fieldtype": "Link",
      "options": "Project"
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