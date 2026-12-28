{
    # Nombre que aparecerá en Odoo.
    'name': 'Gestión de Tareas',

    # Versión de nuestro módulo.
    'version': '1.0',

    # Descripción breve.
    'summary': 'Módulo para gestionar tareas pendientes',

    # Descripción general.
    'description': 'Permite registrar y administrar tareas.',

    # Autor del desarrollo.
    'author': 'Desarrollo personalizado',

    # Categoría del módulo.
    'category': 'Productivity',

    # Dependencias necesarias para funcionar.
    'depends': ['base', 'hr'],

    # Archivos XML y datos que Odoo debe cargar.
    'data': [
        'security/ir.access.csv',
        'views/tarea.xml',
        'views/empleado.xml'
    ],

    # Permite instalar el módulo.
    'installable': True,

    # Identifica el módulo como una aplicación.
    'application': True,
}