from odoo import fields, models


class BiblioWebBook(models.Model):
    _name = 'biblio.web.book'
    _description = 'Livre présenté sur le site'
    _order = 'name'

    name = fields.Char('Titre', required=True)
    author = fields.Char('Auteur')
    copies_available = fields.Integer('Exemplaires disponibles')
    summary = fields.Text('Résumé')
    is_published = fields.Boolean('Publié sur le site')
    internal_note = fields.Char('Note interne', help="Confidentiel : ne doit jamais apparaître sur le site.")
