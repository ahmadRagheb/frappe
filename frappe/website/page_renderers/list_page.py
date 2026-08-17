import frappe
from frappe.website.page_renderers.template_page import TemplatePage


class ListPage(TemplatePage):
	def can_render(self):
		# db lookups are case insensitive, so use the doctype name as stored in the db,
		# the controller can only be imported using the exact name
		self.doctype = frappe.db.exists("DocType", self.path, True)
		return bool(self.doctype)

	def render(self):
		frappe.local.form_dict.doctype = self.doctype
		self.set_standard_path("list")
		return super().render()
