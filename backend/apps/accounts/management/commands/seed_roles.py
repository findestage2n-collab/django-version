"""account/management/commands/seed_roles.py

    Ce fichier contient la commande de gestion Django pour créer les rôles (groupes) et leur affecter les permissions. 
    Elle utilise la fonction `apply_roles` du module `role_seeder` pour appliquer les rôles et leurs permissions à la base de données.
    Lors de l'exécution de la commande, elle affiche le nombre de permissions affectées à chaque rôle dans la sortie standard.

    la commande execute est : python manage.py seed_roles 
    Cette commande est idempotente, ce qui signifie qu'elle peut être exécutée plusieurs fois sans créer de doublons ou modifier les rôles existants.
    Lors de l'exécution de la commande, elle affiche le nombre de permissions affectées à chaque rôle dans la sortie standard.
    

"""


from django.core.management.base import BaseCommand

from apps.accounts.infrastructure.role_seeder import apply_roles


class Command(BaseCommand):
    help = "Crée les rôles (groupes) et leur affecte les permissions. Idempotent."

    def handle(self, *args, **options):
        for role, count in apply_roles().items():
            self.stdout.write(f"{role}: {count} permission(s)")
