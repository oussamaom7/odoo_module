from odoo import models, fields

class Project(models.Model):
    _name = 'tp_gestion_projets.project'
    _description = 'Project Management'

    name = fields.Char('Project Name', required=True)
    description = fields.Text('Description')
    start_date = fields.Date('Start Date')
    end_date = fields.Date('End Date')
    status = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], default='draft')
