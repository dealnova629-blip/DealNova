# DealNova Cloud V1
Prototype statique français, sans paiement ni collecte applicative de données. Aucun abonnement obligatoire pour le test local. GitHub Pages public est un hébergement de démonstration, pas une solution à présumer autorisée pour une boutique commerciale : vérifier ses conditions avant toute activation commerciale et choisir un hébergeur autorisant l'affiliation si nécessaire.

## Test local privé (Windows ou Linux)
Installer Python 3 si nécessaire. Depuis le dossier extrait :
```
python scripts/build.py
python -m unittest discover -s tests
python -m http.server 8000 --bind 127.0.0.1 --directory site
```
Ouvrir http://127.0.0.1:8000. Ctrl+C arrête le serveur.

## Déploiement Cloud de démonstration (public)
1. Créer un compte GitHub gratuit et un dépôt public `dealnova` avec branche `main`.
2. Extraire le ZIP et envoyer tout le contenu, y compris `.github`, via Git ou l'interface GitHub. Ne jamais envoyer de secrets.
3. Settings > Pages > Build and deployment > Source > GitHub Actions.
4. Actions > Build and deploy prototype > Run workflow. Autoriser les workflows si nécessaire.
5. Consulter l'URL affichée dans le job deploy. Le site est public, pas privé. Ne publier aucune donnée personnelle.
6. Les exécutions planifiées sont indicatives, peuvent être retardées ou désactivées par GitHub. Pour arrêter : désactiver le workflow et retirer le site Pages.

## Intégration future (non activée)
Le moteur accepte un flux JSON normalisé, pas directement une API Admitad. Un adaptateur spécifique reste à développer après approbation et réception de la documentation du partenaire. Format : tableau d'objets avec title, category, price, old_price, url (lien affilié HTTPS), expires_at (ISO 8601 avec fuseau). Une devise unique par flux. Les prix barrés ne sont pas affichés. Aucun réseau social, IA externe, paiement ou reporting de commissions n'est connecté.
Ne pas activer le mode live avant validation juridique, fiscale, bancaire, contractuelle et de l'hébergeur. Le verrou requiert mode live, compliance_approved true, variable DEALNOVA_APPROVED=yes et liste allowed_hosts. Le secret DEALNOVA_FEED_URL contient l'URL autorisée. Ces verrous sont des contrôles techniques, pas une certification juridique. En cas d'échec de collecte, le workflow échoue et le dernier catalogue peut rester publié ; les offres expirées sont masquées côté navigateur.

## Vérifications restantes
Statut et fiscalité marocains, CNSS, Office des Changes et banque, CNDP, contrat de travail, marque DealNova, pays ciblés, conditions des partenaires et de l'hébergement, mentions légales définitives. Aucun revenu garanti. Les offres gratuites et quotas peuvent changer.
