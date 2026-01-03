from odoo import models, fields

class GestionJury(models.Model):
    _name = 'gestion.jury'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Gestion des Jurys'

    name = fields.Char(string='Intitulé', required=True, default="Soutenance PFA 2026")
    president = fields.Char(string='Président du Jury', default="MIRBAH Abdelhak")
    date_passage = fields.Datetime(string='Date et Heure')
    salle = fields.Char(string='Lieu / Salle')
    membres = fields.Text(string='Membres du Jury')
    decision = fields.Selection([
        ('valide', 'Validé'),
        ('ajourne', 'Ajourné'),
        ('refuse', 'Refusé')
    ], string='Décision', default='valide')
    note = fields.Float(string='Note Finale')
