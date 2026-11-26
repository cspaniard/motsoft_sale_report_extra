from odoo import fields, models


class SaleReport(models.Model):
    _inherit = 'sale.report'

    partner_shipping_id = fields.Many2one(
        'res.partner', string='Dirección de envío', readonly=True)

    def _select_additional_fields(self, fields):
        fields['partner_shipping_id'] = ", s.partner_shipping_id AS partner_shipping_id"
        return super()._select_additional_fields(fields)

    def _group_by_sale(self, groupby=''):
        res = super()._group_by_sale(groupby)
        res += ", s.partner_shipping_id"
        return res
