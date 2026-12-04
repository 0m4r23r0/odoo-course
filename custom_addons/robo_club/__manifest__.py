# -*- coding: utf-8 -*-
{
    'name': "Клуб робототехники",
    'summary': "Занятия, задания, отчёты наставников",
    'description': "Учёт занятий клуба робототехники: задания, баллы, отчёты",
    'author': "Павлова Ю. Б., группа КТ-31-25",
    'category': 'Uncategorized',
    'version': '18.0.1.1.0',
    'license': 'LGPL-3',
    'depends': ['base', 'mail', 'crm', 'website', 'portal'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'reports/robo_lesson_report.xml',
        'views/crm_lead.xml',
        'wizard/notify.xml',
        'views/templates.xml',
    ],
    'installable': True,
    'application': True,
}
