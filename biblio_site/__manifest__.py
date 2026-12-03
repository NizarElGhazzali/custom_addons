{
    'name': 'Médiathèque — site web',
    'summary': "Exercice à rendre du chapitre 11 : contrôleurs et site web",
    'version': '1.0.0',
    'category': 'Training',
    'author': 'HELB — Cours ERP',
    'license': 'LGPL-3',
    'depends': ['website'],
    'data': [
        'security/ir.model.access.csv',
        'views/book_views.xml',
        'views/book_templates.xml',
        'data/book_data.xml',
    ],
    'application': True,
}
