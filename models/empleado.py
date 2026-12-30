
# Importamos las clases necesarias del framework Odoo.
# models permite definir y extender modelos.
# fields permite declarar campos y relaciones.
# api proporciona decoradores como @api.depends, @api.constrains y @api.onchange
from odoo import models, fields, api

# Definimos la clase Empleado.
# Esta clase permitirá extender el modelo estándar de empleados de Odoo.
class Empleado(models.Model):

    # _inherit indica que vamos a extender un modelo existente,
    # en este caso, el modelo estándar de empleados de Odoo.
    _inherit = 'hr.employee'

    # Definimos una relación One2many.
    # Permite consultar todas las tareas asociadas a un empleado.
    task_ids = fields.One2many(

        # Modelo relacionado: donde están almacenadas las tareas.
        'gestion.tarea',

        # Campo Many2one del modelo gestion.tarea que establece
        # la relación con el empleado.
        'employee_id',

        # Etiqueta que aparecerá en la interfaz de Odoo.
        string = 'Tareas asignadas'
    )

    # Calcula la cantidad de tareas asignadas al empleado
    task_count = fields.Integer(
        string = 'Cantidad de tareas',
        compute = '_compute_task_count'
    )

    # Calcula la cantidad de tareas completadas por el empleado
    completed_task_count = fields.Integer(
        string = 'Cantidad de tareas completadas',
        compute = '_compute_completed_task_count'
    )

    # Calcula la cantidad de tareas pendientes por el empleado
    pending_task_count = fields.Integer(
        string = 'Cantidad de tareas pendientes',
        compute = '_compute_pending_task_count'
    )

    # Calcula el número de tareas asignadas a cada empleado.
    @api.depends('task_ids')
    def _compute_task_count(self):
        for empleado in self:
            empleado.task_count = len(empleado.task_ids)

    # Calcula el número de tareas completadas por cada empleado.
    @api.depends('task_ids.completed')
    def _compute_completed_task_count(self):
        for empleado in self:
            empleado.completed_task_count = sum(
                tarea.completed for tarea in empleado.task_ids
            )

    # Calcula el número de tareas pendientes por cada empleado.
    @api.depends('task_ids.completed')
    def _compute_pending_task_count(self):
        for empleado in self:
            empleado.pending_task_count = sum(
                not tarea.completed for tarea in empleado.task_ids
            )


