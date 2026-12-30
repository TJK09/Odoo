from odoo import models, fields

class Device(models.Model):
    _name = "repair_request.device"
    _description = "Device"

    name = fields.Char(string="Device Name", required=True)
    brand = fields.Char(string="Brand", required=True)
    serial_number = fields.Char(string="Serial Number", required=True)
    arrived_date = fields.Date(string="Arrived Date", required=True)
    under_warranty = fields.Boolean(string="Under Warranty", default=False)
    repair_ids = fields.One2many("repair.request", "device_id", string="Repair Requests")

