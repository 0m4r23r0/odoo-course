# -*- coding: utf-8 -*-
from odoo import api, fields, models, exceptions


class Lesson(models.Model):
    _name = 'robo.lesson'
    _inherit = ['mail.thread']
    _description = 'Занятие кружка'

    name = fields.Char(
        string='Наименование занятия',
        required=True
    )
    date = fields.Datetime(
        string='Дата и время занятия',
        required=True,
        default=fields.Datetime.now
    )
    publish_on_site = fields.Boolean(
        string='Опубликовать на сайте',
        default=False
    )
    task_ids = fields.One2many(
        comodel_name='robo.task',
        inverse_name='lesson_id',
        string='Задания занятия'
    )
    member_ids = fields.Many2many(
        comodel_name='res.users',
        string='Список участников'
    )
    report_id = fields.Many2one(
        comodel_name='robo.report',
        string='Отчёт наставника'
    )
    member_count = fields.Integer(
        string='Количество участников',
        compute='_compute_member_count'
    )
    best_task = fields.Char(
        string='Лучшее задание',
        readonly=True
    )

    @api.onchange('report_id')
    def _onchange_report_id(self):
        if self.report_id and not self.name:
            self.name = self.report_id.name

    @api.constrains('name')
    def _check_unique_name(self):
        for record in self:
            duplicate = self.search([
                ('name', '=', record.name),
                ('id', '!=', record.id),
            ])
            if duplicate:
                raise exceptions.ValidationError(
                    'Занятие с названием "%s" уже существует!'
                    % record.name
                )

    @api.depends('member_ids')
    def _compute_member_count(self):
        for record in self:
            record.member_count = len(record.member_ids)

    def action_find_best_task(self):
        for record in self:
            if record.task_ids:
                best = max(record.task_ids, key=lambda t: t.score)
                record.best_task = '%s (%s)' % (best.name or '', best.score)
            else:
                record.best_task = 'Заданий нет'


class Report(models.Model):
    _name = 'robo.report'
    _description = 'Отчёт наставника'

    name = fields.Char(
        string='Наименование отчёта',
        required=True
    )
    date = fields.Datetime(
        string='Дата составления',
        required=True
    )
    text = fields.Html(string='Текст отчёта')
    mentor = fields.Many2one(
        comodel_name='res.users',
        string='Наставник'
    )
    assistant = fields.Many2one(
        comodel_name='res.users',
        string='Помощник наставника'
    )
    lesson_id = fields.Many2one(
        comodel_name='robo.lesson',
        string='Занятие'
    )


class Task(models.Model):
    _name = 'robo.task'
    _description = 'Задание'

    name = fields.Char(string='Название задания')
    score = fields.Integer(string='Баллы за выполнение')
    state = fields.Selection(
        [('not_done', 'Не выполнено'),
         ('done', 'Выполнено')],
        default='not_done',
        string='Статус'
    )
    lesson_id = fields.Many2one(
        comodel_name='robo.lesson',
        string='Занятие'
    )
