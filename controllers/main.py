from odoo import http
from odoo.http import request

class RealEstateAPI(http.Controller):

    def _get_partner_from_token(self, token):
        return request.env['res.partner'].sudo().search([('property_token', '=', token)], limit=1)

    @http.route('/api/properties', type='json', auth='none', methods=['POST'], csrf=False)
    def create_property(self, **post):
        token = post.get('token')
        partner = self._get_partner_from_token(token)
        if not partner:
            return {'error': 'Token inválido'}

        try:
            values = {
                'name': post.get('title'),
                'list_price': post.get('price'),
                'address': post.get('address'),
                'beds': post.get('beds'),
                'baths': post.get('baths'),
                'type': post.get('type'),
                'sqft': post.get('sqft'),
                'website_published': True,
                'partner_id': partner.id,
            }

            prop = request.env['product.template'].sudo().create(values)
            return {'success': True, 'id': prop.id}
        except Exception as e:
            return {'error': str(e)}

    @http.route('/api/properties', type='json', auth='none', methods=['GET'], csrf=False)
    def get_properties(self, **post):
        token = post.get('token')
        partner = self._get_partner_from_token(token)
        if not partner:
            return {'error': 'Token inválido'}

        props = request.env['product.template'].sudo().search([('partner_id', '=', partner.id), ('active', '=', True)])
        result = []
        for p in props:
            result.append({
                'id': p.id,
                'title': p.name,
                'price': p.list_price,
                'address': p.address,
                'beds': p.beds,
                'baths': p.baths,
                'type': p.type,
                'sqft': p.sqft,
                'published': p.website_published,
            })
        return {'success': True, 'properties': result}

    @http.route('/api/properties/<int:prop_id>', type='json', auth='none', methods=['PUT'], csrf=False)
    def update_property(self, prop_id, **post):
        token = post.get('token')
        partner = self._get_partner_from_token(token)
        if not partner:
            return {'error': 'Token inválido'}

        prop = request.env['product.template'].sudo().search([('id', '=', prop_id), ('partner_id', '=', partner.id)], limit=1)
        if not prop:
            return {'error': 'Propiedad no encontrada'}

        prop.write({
            'name': post.get('title', prop.name),
            'list_price': post.get('price', prop.list_price),
            'address': post.get('address', prop.address),
            'beds': post.get('beds', prop.beds),
            'baths': post.get('baths', prop.baths),
            'type': post.get('type', prop.type),
            'sqft': post.get('sqft', prop.sqft),
        })
        return {'success': True, 'updated': True}

    @http.route('/api/properties/<int:prop_id>', type='json', auth='none', methods=['DELETE'], csrf=False)
    def delete_property(self, prop_id, **post):
        token = post.get('token')
        partner = self._get_partner_from_token(token)
        if not partner:
            return {'error': 'Token inválido'}

        prop = request.env['product.template'].sudo().search([('id', '=', prop_id), ('partner_id', '=', partner.id)], limit=1)
        if not prop:
            return {'error': 'Propiedad no encontrada'}

        prop.write({'active': False, 'website_published': False})
        return {'success': True, 'archived': True}
