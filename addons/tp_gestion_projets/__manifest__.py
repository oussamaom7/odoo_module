{
    'name': 'TP Gestion Projets',
    'version': '1.0',
    'summary': 'Module de gestion de projets pour EMSI',
    "category": "Training",
    'author': 'EMSI',
    'depends': ['base'],
    'data': [
        'views/project_views.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': True,
}