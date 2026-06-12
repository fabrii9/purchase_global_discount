##############################################################################
# For copyright and license notices, see __manifest__.py file in module root
# directory
##############################################################################
from odoo import fields, models


class PurchaseGlobalDiscountWizard(models.TransientModel):
    _name = "purchase.order.global_discount.wizard"
    _description = "Transient model to apply global discounts on POs"

    amount = fields.Float(
        "Discount",
        required=True,
    )
    discount_field = fields.Selection(
        selection=[
            ("discount", "Discount 1 (native)"),
            ("discount2", "Discount 2"),
            ("discount3", "Discount 3"),
        ],
        string="Apply to",
        default="discount",
        required=True,
    )

    def confirm(self):
        self.ensure_one()
        order = self.env["purchase.order"].browse(self._context.get("active_id", False))
        order.order_line.write({self.discount_field: self.amount})
        return True
