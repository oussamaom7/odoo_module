from odoo import models, fields, api

class Note(models.Model):
    _name = "evaluation.note"
    _description = "Note et Commentaire"

    student_name = fields.Char(string="Nom de l'étudiant", required=True)
    note = fields.Float(string="Note /20", required=True)
    commentaire = fields.Text(string="Commentaire")
    
    evaluation_id = fields.Many2one(
        "evaluation.evaluation",
        string="Évaluation",
        ondelete="cascade"
    )

    appreciation = fields.Char(
        string="Appréciation",
        compute="_compute_appreciation",
        store=True
    )

    @api.depends("note")
    def _compute_appreciation(self):
        for rec in self:
            if rec.note >= 16:
                rec.appreciation = "Excellent"
            elif rec.note >= 12:
                rec.appreciation = "Bien"
            elif rec.note >= 10:
                rec.appreciation = "Passable"
            else:
                rec.appreciation = "Insuffisant"
