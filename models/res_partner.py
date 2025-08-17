from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    property_token = fields.Char(string='Token API')
