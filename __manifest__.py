{
    'name': 'Project Extension',
    'version': '0.0.1',
    'summary': 'Projektmodul anpassung an die Anforderungen der GREENBAY GmbH',
    'description': """
        Dieses Modul setzt automatisch ein Präfix für Ticketnummern in Odoo.
        Es wird ein Präfix in der Form "PROJEKTABKÜRZUNG-123" erstellt.
        Subtasks bekommen Automatisch das Project zugeordnet

        Reviewer werden hinzugefügt und Benarichtigt. Es gibt asußerdm ein Feld für den Merge Request
    """
    ,
    'category': 'Project',
    'author': 'GREENBAY Software',
    'license': 'LGPL-3',
    'depends': ['base', 'project'],
    'data': [
        'views/project_project_view.xml',
        'views/project_task_view.xml',
        'views/project_tasks_reviewer.xml',
    ],
    'application': False,
    'installable': True,
}  