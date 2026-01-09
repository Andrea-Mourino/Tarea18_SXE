# -*- coding: utf-8 -*-
# from odoo import http


# class HospitalMedico(http.Controller):
#     @http.route('/hospital_medico/hospital_medico', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/hospital_medico/hospital_medico/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('hospital_medico.listing', {
#             'root': '/hospital_medico/hospital_medico',
#             'objects': http.request.env['hospital_medico.hospital_medico'].search([]),
#         })

#     @http.route('/hospital_medico/hospital_medico/objects/<model("hospital_medico.hospital_medico"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('hospital_medico.object', {
#             'object': obj
#         })

