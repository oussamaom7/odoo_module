from odoo import models, fields

class Evaluation(models.Model):
    _name = "evaluation.evaluation"
    _description = "Evaluation"

    name = fields.Char(string="Titre de l'évaluation", required=True)
    matiere = fields.Char(string="Matière", required=True)
    date = fields.Date(string="Date de l'évaluation", required=True)
    coefficient = fields.Float(string="Coefficient", default=1.0)
    note_ids = fields.One2many(
        "evaluation.note",
        "evaluation_id",
        string="Notes"
    )
