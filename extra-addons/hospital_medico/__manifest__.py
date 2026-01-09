# -*- coding: utf-8 -*-
{
    'name': "hospital_medico",

    'summary': "Modulo de gestion de hospital medico",

    'description': """
Gestion de un módulo de Hospital con médicos, pacientes y diagnósticos
    """,

    'author': "Andrea Mouriño",
    'website': "https://www.yourcompany.com",

    'category': 'Uncategorized',
    'version': '0.1',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',    
        'demo/demo.xml',          
    ],
    'demo': ['demo/demo.xml',],                  
}
