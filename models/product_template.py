from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    address = fields.Char(string='Dirección')
    beds = fields.Integer(string='Camas')
    baths = fields.Integer(string='Baños')
    type = fields.Selection([
        ('casa', 'Casa'),
        ('departamento', 'Departamento'),
        ('terreno', 'Terreno'),
    ], string='Tipo de Propiedad')
    sqft = fields.Float(string='Metros cuadrados')
    partner_id = fields.Many2one('res.partner', string='Afiliado')
