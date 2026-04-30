{
    'name': 'Modoock - Morocco Digital Payroll',
    'version': '18.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Complete Moroccan payroll management: CNSS, IGR, Payslips, E-declarations',
    'description': '''
Morocco Digital Payroll
=======================
✓ Professional payslips
✓ Modifiable CNSS and IGR rates per company
✓ Monthly CNSS declaration
✓ State 9421 (Direct XML)
✓ Certificates and contracts (CDD/CDI/INTERNSHIP)
✓ Digital signature
✓ Exempt allowances and taxable bonuses
✓ Automatic sequences (employee, contract)
✓ CIMR management, seniority
✓ Excel exports and analysis
    ''',
    'author': 'Modoock',
    'website': 'https://www.modoock.com',
    'depends': [
        'odooapp_hr_mdck_payroll',
        'hr_contract',
        'web',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/l10n_ma_hr_payroll_data.xml',
        'data/l10n_ma_hr_payroll_data_employe.xml',
        
        # Wizard views BEFORE menus
        'wizard/hr_payroll_cnss_declaration_views.xml',
        'wizard/hr_payroll_etat_9421_views.xml',
        
        # Then regular views
        'views/res_company_views.xml',
        'views/hr_employee_views.xml',
        'views/hr_contract_views.xml',
        'views/hr_payslip_views.xml',
        
        # Menu LAST (after actions are defined)
        'views/menu_views.xml',
        
        # Reports
        'report/payslip_report.xml',
        'report/payslip_template.xml',
        'report/contract_cdd_template.xml',
        'report/contract_cdi_template.xml',
        'report/contract_stage_template.xml',
        'report/certificat_travail_template.xml',
        'report/attestation_salaire_template.xml',
    ],
    'demo': [
        'demo/hr_payroll_demo.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
}