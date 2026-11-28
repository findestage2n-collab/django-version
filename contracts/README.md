# Contrats d'API

`openapi/schema.yaml` est le **contrat unique** entre le backend et ses clients (Vue.js, puis Flutter).
Il est généré depuis le code Django (drf-spectacular) et versionné dans Git.

```bash
make schema     # régénère schema.yaml puis les types TypeScript du frontend
```

La CI échoue si le fichier versionné diffère du code : un changement d'API est donc toujours
visible dans la Pull Request, et les clients se mettent à jour à partir du même fichier.

Mobile : générer un client Dart à partir de ce fichier (voir `mobile/ARCHITECTURE.md`).
