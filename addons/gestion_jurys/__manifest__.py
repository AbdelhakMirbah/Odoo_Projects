{
    'name': 'Gestion des Jurys',
    'version': '1.0',
    'author': 'Abdelhak Mirbah',
    'category': 'Education',
    'description': "Module pour la gestion des soutenances, des jurys et des décisions.",
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/jury_views.xml',
    ],
    'installable': True,
    'application': True,
}
