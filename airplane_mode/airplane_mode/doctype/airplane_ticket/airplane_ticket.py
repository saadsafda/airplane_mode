# Copyright (c) 2025, Zain and contributors
# For license information, please see license.txt
import random
from frappe.utils import flt
import frappe
from frappe.model.document import Document


class AirplaneTicket(Document):
	def before_insert(self):
		# Generate a seat like <random number><random letter A-E>
		number = random.randint(1, 99)  # 1–99
		letter = random.choice(["A", "B", "C", "D", "E"])
		self.seat = f"{number}{letter}"

	def validate(self):
        # Ensure add_ons child table has unique add-on types
		seen = set()
		unique_rows = []
		for row in self.add_ons:
			if row.add_on_type not in seen:
				seen.add(row.add_on_type)
				unique_rows.append(row)
		# Replace with only unique rows
		self.set("add_ons", unique_rows)
        
	def before_save(self):
		self.total_amount = flt(self.flight_price) + sum(flt(row.amount) for row in self.add_ons)

	def before_submit(self):
		if self.status != "Boarded":
			frappe.throw("You can only submit the Airplane Ticket if the status is set to 'Boarded'.")
