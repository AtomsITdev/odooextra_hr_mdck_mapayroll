from odoo import api, fields, models

class HrContract(models.Model):
    _inherit = 'hr.contract'
    
    # Numéro contrat automatique
    contract_number = fields.Char(
        string="N° Contrat",
        readonly=True,
        copy=False,
        default=lambda self: self.env['ir.sequence'].next_by_code('hr.contract.number')
    )
    
    # Type contrat étendu
    contract_type_ma = fields.Selection([
        ('cdi', 'CDI - Contrat Durée Indéterminée'),
        ('cdd', 'CDD - Contrat Durée Déterminée'),
        ('stage', 'Stage'),
    ], string="Type Contrat Maroc", default='cdi')
    
    # CIMR
    cimr_active = fields.Boolean(string="Activer CIMR", default=False)
    taux_cimr_employee = fields.Float(string="Taux CIMR Salarié (%)", default=3)
    taux_cimr_employer = fields.Float(string="Taux CIMR Patronal (%)", default=6)
    
    # Primes taxables
    prime_anciennete = fields.Float(string="Prime Ancienneté")
    prime_rendement = fields.Float(string="Prime Rendement")
    prime_responsabilite = fields.Float(string="Prime Responsabilité")
    prime_autre = fields.Float(string="Autre Prime")
    
    # Indemnités exonérées
    indemnite_transport = fields.Float(string="Indemnité Transport")
    indemnite_representation = fields.Float(string="Indemnité Représentation")
    indemnite_logement = fields.Float(string="Indemnité Logement")
    indemnite_autre = fields.Float(string="Autre Indemnité")
    
    # Logement social
    logement_social = fields.Boolean(string="Logement Social", default=False)
    montant_logement_social = fields.Float(string="Montant Logement Social")
    
    # Plan épargne
    plan_epargne = fields.Boolean(string="Plan Épargne", default=False)
    montant_plan_epargne = fields.Float(string="Montant Plan Épargne")
    
    # Total primes et indemnités
    total_primes = fields.Float(
        string="Total Primes",
        compute='_compute_totals',
        store=True
    )
    total_indemnites = fields.Float(
        string="Total Indemnités",
        compute='_compute_totals',
        store=True
    )
    
    @api.depends('prime_anciennete', 'prime_rendement', 
                 'prime_responsabilite', 'prime_autre',
                 'indemnite_transport', 'indemnite_representation',
                 'indemnite_logement', 'indemnite_autre')
    def _compute_totals(self):
        for contract in self:
            contract.total_primes = (
                contract.prime_anciennete +
                contract.prime_rendement +
                contract.prime_responsabilite +
                contract.prime_autre
            )
            contract.total_indemnites = (
                contract.indemnite_transport +
                contract.indemnite_representation +
                contract.indemnite_logement +
                contract.indemnite_autre
            )