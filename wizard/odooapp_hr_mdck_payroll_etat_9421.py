from odoo import api, fields, models
import base64
from lxml import etree
from datetime import datetime

class HrPayrollEtat9421(models.TransientModel):
    _name = 'hr.payroll.etat.9421'
    _description = 'Etat 9421 XML'
    
    date_from = fields.Date(string='Date Début', required=True)
    date_to = fields.Date(string='Date Fin', required=True)
    company_id = fields.Many2one('res.company', string='Société',
                                  default=lambda self: self.env.company)
    annee = fields.Integer(string='Année', required=True,
                           default=lambda self: datetime.now().year)
    
    xml_file = fields.Binary(string='Fichier XML', readonly=True)
    xml_filename = fields.Char(string='Nom Fichier')
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('done', 'Généré')
    ], default='draft')
    
    def action_generate_9421(self):
        """Generate 9421 XML file"""
        self.ensure_one()
        
        # Get payslips
        payslips = self.env['hr.payslip'].search([
            ('date_from', '>=', self.date_from),
            ('date_to', '<=', self.date_to),
            ('state', '=', 'done'),
            ('company_id', '=', self.company_id.id),
        ])
        
        # Build XML
        root = etree.Element('DeclarationIRProfessionnel')
        root.set('annee', str(self.annee))
        
        # Identifiant
        identifiant = etree.SubElement(root, 'identifiant')
        etree.SubElement(identifiant, 'if').text = self.company_id.vat or ''
        etree.SubElement(identifiant, 'identiteDeclarant').text = self.company_id.name
        
        # Declarations
        declarations = etree.SubElement(root, 'declarations')
        
        for slip in payslips:
            emp = slip.employee_id
            
            # Get values
            brut = sum(slip.line_ids.filtered(lambda l: l.code == 'BRUT').mapped('total'))
            irpp = sum(slip.line_ids.filtered(lambda l: l.code == 'IRPP').mapped('total'))
            
            if irpp <= 0:
                continue
            
            # Employee declaration
            declaration = etree.SubElement(declarations, 'declaration')
            etree.SubElement(declaration, 'cin').text = emp.cin or ''
            etree.SubElement(declaration, 'nom').text = emp.name or ''
            etree.SubElement(declaration, 'revenuBrut').text = f"{brut:.2f}"
            etree.SubElement(declaration, 'impotRetenu').text = f"{irpp:.2f}"
        
        # Generate XML string
        xml_string = etree.tostring(root, pretty_print=True, xml_declaration=True, 
                                     encoding='UTF-8')
        
        # Save
        filename = f'Etat_9421_{self.annee}.xml'
        self.write({
            'xml_file': base64.b64encode(xml_string),
            'xml_filename': filename,
            'state': 'done',
        })
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': self._name,
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
        }