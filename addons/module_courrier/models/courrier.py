from odoo import models, fields

class Courrier(models.Model):
    _name = "courrier.courrier"
    _description = "Courrier"

    name = fields.Char(string="Objet", required=True)
    expediteur = fields.Char(string="Expéditeur")
    date_reception = fields.Date(string="Date de réception")
    description = fields.Text(string="Description")