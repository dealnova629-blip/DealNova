# DealNova V3 — préparation, non commerciale
Importer config, scripts, site, tests et README.md à la racine du dépôt existant. Conserver deploy.yml. GitHub Pages reste en démonstration. Aucun secret ni export réel dans le dépôt public.

Tests : `python -m unittest discover -s tests` puis `python scripts/build.py`.

Six partenaires sont configurés mais désactivés. Aucun connecteur API réel ni paiement n'est fourni. Le moteur sait traiter des exports JSON normalisés locaux autorisés (un fichier temu.json, jumia.json, aliexpress.json, amazon.json, admitad.json ou awin.json). Chaque ligne : title, category, price (MAD), merchant, currency (MAD), url (HTTPS autorisé), checked_at et expires_at (ISO 8601 avec fuseau). Les dates doivent refléter les données réelles, jamais être inventées. Les exports natifs des partenaires nécessiteront des adaptateurs après accès aux documentations privées. Le moteur rejette les prix invalides, doublons, liens hors liste et données périmées. Pas de scraping, pas de suivi visiteurs, pas de photos tierces.

Le mode commercial reste interdit dans GitHub Actions et exige une validation humaine des neuf contrôles, DEALNOVA_APPROVED=yes et DEALNOVA_FEED_DIR sur un environnement séparé. Ne pas activer avant validation fiscale, bancaire, contractuelle et hébergement. Aucun déploiement commercial automatique n'est fourni. Les mentions légales devront être complétées avant lancement. Le site reste noindex. Cloudflare Workers Free est un candidat à confirmer.
