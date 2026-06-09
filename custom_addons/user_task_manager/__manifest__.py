{
    "name": "User Task Manager",
    "version": "1.0",
    "category": "Productivity",
    "summary": "Modulo para gestionar tareas asignadas por usuario",
    "description": """
        Gestor de tareas asignadas por usuario.
    """,
    "author": "BlueHat",
    "website": "",
    "depends": ["base"],
    "data": [
        "security/task_security.xml",
        "security/ir.model.access.csv",
        "views/task_views.xml",
    ],
    "installable": True,
    "application": True,

    },
}