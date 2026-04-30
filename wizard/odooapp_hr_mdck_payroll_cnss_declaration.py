from odoo import api, fields, models
from datetime import datetime
import base64
from io import BytesIO
import xlsxwriter

class HrPayrollCnssDeclaration(models.TransientModel):
    _name = 'hr.payroll.cnss.declaration'
    _description = 'Déclaration CNSS Mensuelle'
    
    date_from = fields.Date(string='Date Début', required=True)
    date_to = fields.Date(string='Date Fin', required=True)
    company_id = fields.Many2one('res.company', string='Société', 
                                  default=lambda self: self.env.company)
    
    report_file = fields.Binary(string='Fichier', readonly=True)
    report_filename = fields.Char(string='Nom Fichier')
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('done', 'Généré')
    ], default='draft')
    
    def action_generate_cnss(self):
        """Generate CNSS declaration Excel file"""
        self.ensure_one()
        
        # Get payslips
        payslips = self.env['hr.payslip'].search([
            ('date_from', '>=', self.date_from),
            ('date_to', '<=', self.date_to),
            ('state', '=', 'done'),
            ('company_id', '=', self.company_id.id),
        ])
        
        # Create Excel
        output = BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        worksheet = workbook.add_worksheet('Déclaration CNSS')
        
        # Formats
        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#4472C4',
            'font_color': 'white',
            'border': 1
        })
        cell_format = workbook.add_format({'border': 1})
        number_format = workbook.add_format({'border': 1, 'num_format': '#,##0.00'})
        
        # Headers
        headers = ['Matricule', 'CIN', 'Nom', 'Prénom', 'N° CNSS', 
                   'Salaire Brut', 'CNSS Salarié', 'CNSS Patronal', 'Total CNSS']
        for col, header in enumerate(headers):
            worksheet.write(0, col, header, header_format)
            worksheet.set_column(col, col, 15)
        
        # Data
        row = 1
        total_brut = total_cnss_emp = total_cnss_patr = 0
        
        for slip in payslips:
            emp = slip.employee_id
            
            # Get CNSS amounts
            cnss_emp = sum(slip.line_ids.filtered(
                lambda l: l.code == 'CNSS').mapped('total'))
            cnss_patr = sum(slip.line_ids.filtered(
                lambda l: l.code == 'CNSSP').mapped('total'))
            brut = sum(slip.line_ids.filtered(
                lambda l: l.code == 'BRUT').mapped('total'))
            
            worksheet.write(row, 0, emp.matricule or '', cell_format)
            worksheet.write(row, 1, emp.cin or '', cell_format)
            worksheet.write(row, 2, emp.name.split()[0] if emp.name else '', cell_format)
            worksheet.write(row, 3, ' '.join(emp.name.split()[1:]) if emp.name else '', cell_format)
            worksheet.write(row, 4, emp.matricule_cnss or '', cell_format)
            worksheet.write(row, 5, brut, number_format)
            worksheet.write(row, 6, cnss_emp, number_format)
            worksheet.write(row, 7, cnss_patr, number_format)
            worksheet.write(row, 8, cnss_emp + cnss_patr, number_format)
            
            total_brut += brut
            total_cnss_emp += cnss_emp
            total_cnss_patr += cnss_patr
            row += 1
        
        # Totals
        row += 1
        worksheet.write(row, 4, 'TOTAL', header_format)
        worksheet.write(row, 5, total_brut, number_format)
        worksheet.write(row, 6, total_cnss_emp, number_format)
        worksheet.write(row, 7, total_cnss_patr, number_format)
        worksheet.write(row, 8, total_cnss_emp + total_cnss_patr, number_format)
        
        workbook.close()
        output.seek(0)
        
        # Save file
        filename = f'CNSS_{self.date_from}_{self.date_to}.xlsx'
        self.write({
            'report_file': base64.b64encode(output.read()),
            'report_filename': filename,
            'state': 'done',
        })
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': self._name,
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
        }