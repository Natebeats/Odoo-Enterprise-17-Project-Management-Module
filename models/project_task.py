from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re

class ProjectTask(models.Model):
    _inherit = 'project.task'

    ticket_number = fields.Char(string="Ticketnummer", readonly=True, copy=False)
    identifier = fields.Char(string="Ticketbezeichnung")
    name = fields.Char(string="Name", compute="_compute_name", store=True, required=False)

    reviewers = fields.Many2many(
        comodel_name='res.users',
        relation='project_task_reviewer_rel',
        column1='task_id',
        column2='user_id',
        string='Reviewers',
        tracking=True)

    mr_url = fields.Char(
        string='Merge Request',
        tracking=True
    )
    @api.depends('ticket_number', 'identifier')
    def _compute_name(self):
        for task in self:
            base = f"[{task.ticket_number}]" if task.ticket_number else ""
            task.name = f"{base} {task.identifier or ''}".strip()

    @api.model
    def create(self, vals):
        if vals.get('parent_id') and not vals.get('project_id'):
            parent = self.browse(vals['parent_id'])
            vals['project_id'] = parent.project_id.id

        project_id = vals.get('project_id')
        if project_id:
            project = self.env['project.project'].browse(project_id)
            prefix = project.x_project_prefix or 'XXX'

            if not vals.get('ticket_number'):
                existing = self.search([('project_id', '=', project.id)])
                max_num = 0
                for task in existing:
                    match = re.match(rf'{re.escape(prefix)}-(\d+)', task.ticket_number or '')
                    if match:
                        max_num = max(max_num, int(match.group(1)))
                vals['ticket_number'] = f'{prefix}-{max_num + 1}'

        return super().create(vals)

    def write(self, vals):
        if vals.get('parent_id') and not vals.get('project_id'):
            parent = self.browse(vals['parent_id'])
            vals['project_id'] = parent.project_id.id

        project_id = vals.get('project_id')
        if project_id:
            project = self.env['project.project'].browse(project_id)
            prefix = project.x_project_prefix or 'XXX'

            if not vals.get('ticket_number'):
                existing = self.search([('project_id', '=', project.id)])
                max_num = 0
                for task in existing:
                    match = re.match(rf'{re.escape(prefix)}-(\d+)', task.ticket_number or '')
                    if match:
                        max_num = max(max_num, int(match.group(1)))
                vals['ticket_number'] = f'{prefix}-{max_num + 1}'
            
            return super().write(vals)


        if 'reviewers' in vals:
            for record in self:
                old_user_ids = set(record.reviewers.ids)

        res = super().write(vals)

        if 'reviewers' in vals:
            for record in self:
                new_user_ids = set(record.reviewers.ids)
                added_users = new_user_ids - old_user_ids
                if added_users:
                    self._send_email_to_reviewers(record, added_users)

        return res

    def _send_email_to_reviewers(self, record, reviewers_ids):
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        ticket_url = f"{base_url}/web#id={record.id}&model=project.task&view_type=form&"
        for reviewer_id in reviewers_ids:
            user = self.env['res.users'].browse(reviewer_id)
            subject = "Sie wurden als Reviewer hinzugefügt"
            body = (
                f"Hallo {user.name},<br/><br/>"
                f"Sie wurden als Reviewer hinzugefügt.<br/>"
                f"Details:<br/>"
                f"- Projekt: {record.project_id.name}<br/>"
                f"- Ticketname: {record.name}<br/>"
                f'- <a href="{ticket_url}">Zum Ticket</a><br/><br/>'
            )
            mail_values = {
                'subject': subject,
                'body_html': body,
                'email_to': user.partner_id.email,
                'auto_delete': True,
            }
            self.env['mail.mail'].create(mail_values).send()
