from odoo import fields, models

class ResCompany(models.Model):
    _inherit = 'res.company'
    
    # Plafonds
    plafond_secu = fields.Float(
        string="Plafond Sécurité Sociale",
        default=6000,
        help="Plafond mensuel CNSS"
    )
    
    # Taux CNSS modifiables
    taux_cnss_employee = fields.Float(
        string="Taux CNSS Salarié (%)",
        default=4.48,
        help="Taux de cotisation CNSS salariale"
    )
    taux_cnss_employer = fields.Float(
        string="Taux CNSS Patronal (%)",
        default=8.98,
        help="Taux de cotisation CNSS patronale"
    )
    
    # Taux AMO
    taux_amo_employee = fields.Float(
        string="Taux AMO Salarié (%)",
        default=2.26
    )
    taux_amo_employer = fields.Float(
        string="Taux AMO Patronal (%)",
        default=2.26
    )
    taux_amo_participation = fields.Float(
        string="Participation AMO (%)",
        default=1.85
    )
    
    # Autres taux
    taux_formation = fields.Float(
        string="Formation Professionnelle (%)",
        default=1.6
    )
    taux_allocations = fields.Float(
        string="Allocations Familiales (%)",
        default=6.4
    )
    
    # Taux IGR/IRPP
    irpp_tranche_1_taux = fields.Float(string="IRPP Bracket 1 (%)", default=10)
    irpp_tranche_1_min = fields.Float(string="IRPP Bracket 1 Min", default=40000)
    irpp_tranche_1_max = fields.Float(string="IRPP Bracket 1 Max", default=60000)
    irpp_tranche_1_deduc = fields.Float(string="IRPP Bracket 1 Deduction", default=4000)
    
    irpp_tranche_2_taux = fields.Float(string="IRPP Bracket 2 (%)", default=20)
    irpp_tranche_2_min = fields.Float(string="IRPP Bracket 2 Min", default=60000)
    irpp_tranche_2_max = fields.Float(string="IRPP Bracket 2 Max", default=80000)
    irpp_tranche_2_deduc = fields.Float(string="IRPP Bracket 2 Deduction", default=10000)
    
    irpp_tranche_3_taux = fields.Float(string="IRPP Bracket 3 (%)", default=30)
    irpp_tranche_3_min = fields.Float(string="IRPP Bracket 3 Min", default=80000)
    irpp_tranche_3_max = fields.Float(string="IRPP Bracket 3 Max", default=100000)
    irpp_tranche_3_deduc = fields.Float(string="IRPP Bracket 3 Deduction", default=18000)
    
    irpp_tranche_4_taux = fields.Float(string="IRPP Bracket 4 (%)", default=34)
    irpp_tranche_4_min = fields.Float(string="IRPP Bracket 4 Min", default=100000)
    irpp_tranche_4_max = fields.Float(string="IRPP Bracket 4 Max", default=180000)
    irpp_tranche_4_deduc = fields.Float(string="IRPP Bracket 4 Deduction", default=22000)
    
    irpp_tranche_5_taux = fields.Float(string="IRPP Bracket 5 (%)", default=37)
    irpp_tranche_5_min = fields.Float(string="IRPP Bracket 5 Min", default=180000)
    irpp_tranche_5_deduc = fields.Float(string="IRPP Bracket 5 Deduction", default=27400)
    
    # Déductions IRPP
    irpp_deduction_marie = fields.Float(
        string="Spouse Deduction (MAD/month)",
        default=41.67
    )
    irpp_deduction_enfant = fields.Float(
        string="Child Deduction (MAD/month)",
        default=41.67
    )
    irpp_max_enfants = fields.Integer(
        string="Max Number of Children",
        default=6
    )
    
    # Frais professionnels
    frais_pro_taux = fields.Float(
        string="Frais Professionnels (%)",
        default=20
    )
    frais_pro_plafond = fields.Float(
        string="Plafond Frais Pro",
        default=2500
    )
    
    # Infos entreprise
    nombre_employes = fields.Integer(string="Nombre Employés")
    org_ss = fields.Char(string="Organisme SS")
    conv_coll = fields.Char(string="Convention Collective")
    
    # Signature digitale
    signature_digitale = fields.Binary(string="Signature Digitale")
    nom_signataire = fields.Char(string="Nom Signataire")
    fonction_signataire = fields.Char(string="Fonction Signataire")