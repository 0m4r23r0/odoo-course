from markupsafe import Markup, escape

from odoo import api, fields, models
from odoo.exceptions import UserError


class NotifyWizard(models.TransientModel):
    _name = 'robo.wizard.notify'
    _description = 'Уведомление участников занятия'

    lesson_id = fields.Many2one(
        'robo.lesson',
        required=True,
        readonly=True,
        string='Занятие'
    )
    message = fields.Text(required=True, string='Сообщение')
    sent_count = fields.Integer(readonly=True, string='Адресатов')
    done = fields.Boolean(readonly=True)

    @api.model
    def default_get(self, fields_list):
        values = super().default_get(fields_list)
        if 'lesson_id' in fields_list and self.env.context.get('active_model') == 'robo.lesson':
            values['lesson_id'] = self.env.context.get('active_id')
        return values

    def action_send(self):
        self.ensure_one()
        self.lesson_id.check_access('write')
        if self.done:
            return self._reopen_form()
        body = (self.message or '').strip()
        if not body:
            raise UserError('Введите текст сообщения.')
        partners = self.lesson_id.member_ids.partner_id
        if partners:
            self.lesson_id.message_notify(
                body=Markup("<br/>").join(escape(body).splitlines()),
                partner_ids=partners.ids,
                subject=self.lesson_id.name,
            )
        self.write({'sent_count': len(partners), 'done': True})
        return self._reopen_form()

    def _reopen_form(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Уведомить участников',
            'res_model': self._name,
            'res_id': self.id,
            'views': [(False, 'form')],
            'target': 'new',
        }
