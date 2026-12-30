from odoo import fields, models


class RepairRequest(models.Model):
    _name = "repair.request"
    _description = "Repair Request"

    name = fields.Char(string="Title", required=True)
    customer_id = fields.Many2one("res.partner", string="Customer")
    device_id = fields.Many2one("repair_request.device", string= "Device")
    description = fields.Text()
    state = fields.Selection(
        [("new", "New"), ("progress", "In Progress"), ("done", "Done")],
        default="new",
    )
