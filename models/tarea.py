
# Importamos los componentes necesarios de Odoo.
# models permite crear modelos de datos.
# fields permite definir los campos del modelo.
from odoo import models, fields

# Creamos la clase Tarea.
# Heredamos de models.Model para obtener las funcionalidades
class Tarea(models.Model):
    # Nombre técnico con el que Odoo identificará el modelo.
    _name = 'gestion.tarea'

    # Descripción legible del propósito del modelo.
    _description = 'Gestion de tareas'

    # Campo de texto corto para almacenar el nombre de la tarea.
    name = fields.Char(string='Nombre de la tarea')

    # Campo de texto largo para almacenar la descripción.
    description = fields.Text(string='Descripcion')
    
    # Campo booleano para indicar si la tarea está completada.
    # Por defecto, una tarea nueva estará pendiente (False).
    completed = fields.Boolean(string='Completada', default=False)

    # Campo de selección para indicar la prioridad de la tarea
    priority = fields.Selection(
        [
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('high', 'Alta')
        ],
        string = 'Prioridad',
        default = 'medium'
    )

    # Campo fecha que indica la fecha límite en que debe completarse la tarea
    date_deadline = fields.Date(
        string = 'Fecha límite',
        default = fields.Date.today
    )

    # Empleado responsable de la tarea.
    # Establece una relación Many2one con el modelo estándar hr.employee.
    # Cada tarea puede estar asignada a un único empleado.
    employee_id = fields.Many2one(
        'hr.employee',
        string='Empleado',
        default=lambda self: self.env.user.employee_id
    )

    # Obtiene automáticamente el departamento del empleado asignado a la tarea.
    employee_department_id = fields.Many2one(
        related = 'employee_id.department_id',
        string = 'Departamento'
    )