{
    "name": "Gestion des Évaluations",
    "version": "1.0",
    "category": "Education",
    "summary": "Gestion des notes et commentaires des étudiants",
    "description": """
        Module de gestion des évaluations :
        - Notes
        - Commentaires pédagogiques
        - Suivi académique
    """,
    "author": "Oussama Maache",
    "depends": ["base"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "view/evaluation_views.xml",
        "view/note_views.xml",
        "view/menu.xml",
    ],
    "installable": True,
    "application": True,
}
