# -*- coding: utf-8 -*-
# from odoo import http


# class RoboClub(http.Controller):
#     @http.route('/robo_club/robo_club', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/robo_club/robo_club/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('robo_club.listing', {
#             'root': '/robo_club/robo_club',
#             'objects': http.request.env['robo_club.robo_club'].search([]),
#         })

#     @http.route('/robo_club/robo_club/objects/<model("robo_club.robo_club"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('robo_club.object', {
#             'object': obj
#         })

