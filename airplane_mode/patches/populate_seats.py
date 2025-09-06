import frappe
import random

def execute():
    # Fetch all tickets with empty seat values
    tickets = frappe.get_all("Airplane Ticket", filters={"seat": ["is", "not set"]}, pluck="name")

    for ticket_name in tickets:
        number = random.randint(1, 99)  # 1–99
        letter = random.choice(["A", "B", "C", "D", "E"])
        seat = f"{number}{letter}"

        # Update ticket
        frappe.db.set_value("Airplane Ticket", ticket_name, "seat", seat, update_modified=False)

    frappe.db.commit()
