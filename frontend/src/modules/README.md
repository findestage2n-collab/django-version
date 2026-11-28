# Modules frontend

Un dossier par module métier, miroir des modules backend (`backend/apps/<module>`).

```
<module>/
├── api/          # appels HTTP du module (un fichier *.api.ts)
├── components/   # composants propres au module
├── composables/  # logique réactive réutilisable (use*.ts)
├── pages/        # écrans routés (*Page.vue)
├── stores/       # état Pinia partagé, seulement si nécessaire
├── types.ts      # types dérivés du contrat OpenAPI
└── routes.ts     # routes du module (chargées automatiquement)
```

Règles : un module n'importe pas les fichiers internes d'un autre module ; le code commun va
dans `src/shared` (UI) ou `src/core` (API, auth, i18n). Les types viennent de
`core/api/schema.d.ts`, généré depuis `contracts/openapi/schema.yaml` (`npm run api:types`).
