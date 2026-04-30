from odoo import api, fields, models

class HrEmployee(models.Model):
    _inherit = 'hr.employee'
    
    # Séquence automatique
    matricule = fields.Char(
        string="Employee ID",
        readonly=True,
        copy=False,
        default=lambda self: self.env['ir.sequence'].next_by_code('hr.employee.matricule')
    )
    
    # Numéros affiliations
    cin = fields.Char(string="National ID (CIN)")
    matricule_cnss = fields.Char(string="CNSS No")
    matricule_cimr = fields.Char(string="CIMR No")
    matricule_mut = fields.Char(string="Mutual No")
    
    # Variables paie
    abs = fields.Float(string="Absence (hours)", default=0)
    hs25 = fields.Float(string="Overtime 25%", default=0)
    hs50 = fields.Float(string="Overtime 50%", default=0)
    hs100 = fields.Float(string="Overtime 100%", default=0)
    av_sal = fields.Float(string="Salary Advance", default=0)
    rem_mut = fields.Float(string="Mutual Reimbursement", default=0)
    
    # Ancienneté calculée automatiquement
    anciennete_annees = fields.Integer(
        string="Seniority (years)",
        compute='_compute_anciennete',
        store=True
    )
    anciennete_mois = fields.Integer(string='Seniority (Months)', compute='_compute_anciennete')
    currency_id = fields.Many2one('res.currency', string='Currency', related='company_id.currency_id', readonly=True)
    
    @api.depends('contract_id.date_start')
    def _compute_anciennete(self):
        from dateutil.relativedelta import relativedelta
        today = fields.Date.today()
        
        for emp in self:
            if emp.contract_id and emp.contract_id.date_start:
                delta = relativedelta(today, emp.contract_id.date_start)
                emp.anciennete_annees = delta.years
                emp.anciennete_mois = delta.months
            else:
                emp.anciennete_annees = 0
                emp.anciennete_mois = 0