import frappe
from frappe.website.page_renderers.template_page import TemplatePage


class PrintPage(TemplatePage):
	"""
	default path returns a printable object (based on permission)
	/Quotation/Q-0001
	"""

	def can_render(self):
		parts = self.path.split("/", 1)
		if len(parts) != 2:
			return False

		# db lookups are case insensitive, so use the doctype name as stored in the db,
		# the controller can only be imported using the exact name
		doctype = frappe.db.get_value("DocType", parts[0], ("name", "is_virtual"), as_dict=True, cache=True)
		if not doctype:
			return False

		# don't claim the route if the document doesn't exist, let it render a 404 instead
		# of failing while building the print view (virtual doctypes have no table to check)
		if not doctype.is_virtual and not frappe.db.exists(doctype.name, parts[1], True):
			return False

		self.doctype = doctype.name
		self.docname = parts[1]
		return True

	def render(self):
		frappe.form_dict.doctype = self.doctype
		frappe.form_dict.name = self.docname
		self.set_standard_path("printview")
		return super().render()
