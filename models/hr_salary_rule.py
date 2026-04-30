from odoo import fields, models

class HrSalaryRule(models.Model):
    _inherit = 'hr.salary.rule'
    
    # Make rules more flexible with company rates
    def _compute_rule(self, localdict):
        """Override to use company rates"""
        self.ensure_one()
        return super()._compute_rule(localdict)