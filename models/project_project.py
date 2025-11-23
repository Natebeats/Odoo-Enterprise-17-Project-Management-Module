from odoo import models, fields, api

class ProjectProject(models.Model):
    _inherit = 'project.project'

    x_project_prefix = fields.Char(
        string='Projekt-Kürzel',
        size=10,
        required=True,
        help='Eindeutiges Kürzel für die Ticketnummerierung (z. B. ABC)'
    )

    _sql_constraints = [
        ('project_prefix_unique', 'unique(x_project_prefix)', 'Das Projektkürzel muss eindeutig sein.')
    ]

    @api.model
    def create(self, vals):
        if 'x_project_prefix' in vals and vals['x_project_prefix']:
            vals['x_project_prefix'] = vals['x_project_prefix'].upper()
        return super().create(vals)

    def write(self, vals):
        if 'x_project_prefix' in vals and vals['x_project_prefix']:
            vals['x_project_prefix'] = vals['x_project_prefix'].upper()
        return super().write(vals)  