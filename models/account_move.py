from odoo import models, fields


class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_do_samething(self):
        print(self, "insid action_do_samething method")
