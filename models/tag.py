from odoo import models, fields


class tag(models.Model):
    _name = 'tag'
    _description = 'Real Estate'

    name = fields.Char()
