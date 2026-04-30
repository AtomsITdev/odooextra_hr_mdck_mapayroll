from odoo import fields, models

class HrPayslip(models.Model):
    _inherit = 'hr.payslip'
    
    payment_mode = fields.Selection([
        ('cash', 'Cash'),
        ('cheque', 'Check'),
        ('virement', 'Bank Transfer'),
    ], string="Payment Method", default='virement')
    
    # Signature
    signed = fields.Boolean(string="Signed", default=False)
    signature_date = fields.Date(string="Signature Date")