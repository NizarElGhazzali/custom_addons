from odoo import http
from odoo.http import request


class BiblioWebsite(http.Controller):
    @http.route('/livres', type='http', auth='public', website=True, methods=['GET'])
    def book_list(self, **kwargs):
        books = request.env['biblio.web.book'].sudo().search_read(
            [('is_published', '=', True)],
            ['id', 'name', 'author', 'copies_available'],
        )
        return request.render('biblio_site.book_list', {'books': books})

    @http.route('/livres/<int:book_id>', type='http', auth='public', website=True, methods=['GET'])
    def book_detail(self, book_id, **kwargs):
        books = request.env['biblio.web.book'].sudo().search_read(
            [('id', '=', book_id), ('is_published', '=', True)],
            ['name', 'author', 'summary', 'copies_available'],
            limit=1,
        )
        if not books:
            return request.not_found()
        return request.render('biblio_site.book_detail', {'book': books[0]})
