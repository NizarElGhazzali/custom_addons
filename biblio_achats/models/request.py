from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError


class BiblioPurchaseRequest(models.Model):
    _name = 'biblio.purchase.request'
    _description = "Demande d'achat de livre"
    _order = 'date desc, id desc'

    name = fields.Char('Livre demandé', required=True)
    reason = fields.Char('Pourquoi ce livre ?')
    price = fields.Float('Prix estimé')
    librarian_id = fields.Many2one('res.users', string='Bibliothécaire', default=lambda self: self.env.user)
    date = fields.Date('Date', default=fields.Date.context_today)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('submitted', 'Envoyée'),
        ('review', 'À valider'),
        ('done', 'Commandée'),
    ], string='État', default='draft', required=True, readonly=True, copy=False)
    notes = fields.Text('Notes')

    def _is_purchase_manager(self):
        return self.env.su or self.env.user.has_group('biblio_achats.group_purchase_manager')

    @api.model_create_multi
    def create(self, vals_list):
        if not self._is_purchase_manager():
            defaults = self.default_get(['librarian_id', 'state'])
            for vals in vals_list:
                if vals.get('librarian_id', defaults.get('librarian_id')) != self.env.uid:
                    raise AccessError(_("Tu peux uniquement créer des demandes à ton nom."))
                if vals.get('state', defaults.get('state')) != 'draft':
                    raise AccessError(_("Une nouvelle demande doit être créée en brouillon."))
        return super().create(vals_list)

    def write(self, vals):
        if not self._is_purchase_manager():
            if vals.get('state') == 'done':
                raise AccessError(_("Seul un responsable peut valider une demande d'achat."))
            if 'librarian_id' in vals and vals['librarian_id'] != self.env.uid:
                raise AccessError(_("Tu peux uniquement gérer les demandes à ton nom."))

        if 'state' in vals:
            self.check_access('write')
            target = vals['state']
            previous = {'submitted': 'draft', 'review': 'submitted', 'done': 'review'}
            if any(request.state not in (target, previous.get(target)) for request in self):
                raise UserError(_("La demande doit passer par chaque étape dans l'ordre."))
        return super().write(vals)

    def action_submit(self):
        self.write({'state': 'submitted'})

    def action_order(self):
        self.write({'state': 'review'})

    def action_validate(self):
        if not self._is_purchase_manager():
            raise AccessError(_("Seul un responsable peut valider une demande d'achat."))
        self.write({'state': 'done'})
