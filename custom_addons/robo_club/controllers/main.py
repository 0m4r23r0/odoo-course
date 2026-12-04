from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal


class RoboWebsite(http.Controller):
    @http.route('/robo/hello', type='http', auth='public', methods=['GET'])
    def hello(self, **kwargs):
        return request.make_response(
            'Hello, Клуб робототехники!',
            headers=[('Content-Type', 'text/plain; charset=utf-8')],
        )

    @http.route('/robo/lessons', type='http', auth='public',
                website=True, methods=['GET'])
    def lessons_page(self, **kwargs):
        lessons = request.env['robo.lesson'].sudo().search(
            [('publish_on_site', '=', True)], order='date, id',
        )
        return request.render(
            'robo_club.robo_lessons_page', {'lessons': lessons},
        )

    @http.route('/robo/api/status', type='json', auth='public', methods=['POST'])
    def status(self):
        count = request.env['robo.lesson'].sudo().search_count(
            [('publish_on_site', '=', True)],
        )
        return {'ok': True, 'lessons_count': count}


class RoboCustomerPortal(CustomerPortal):
    def _prepare_portal_layout_values(self):
        values = super()._prepare_portal_layout_values()
        values['robo_lesson_count'] = request.env['robo.lesson'].sudo().search_count(
            [('member_ids', 'in', [request.env.uid])],
        )
        return values
