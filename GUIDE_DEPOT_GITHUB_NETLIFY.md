# Guide de dépôt GitHub et Netlify

## Dossier à utiliser

Utiliser le contenu du dossier `PROCUREX_SITE_INSTITUTIONNEL_FINAL_20260626`.

Important : dans GitHub, les fichiers doivent être à la racine du dépôt. La racine doit contenir directement :

- `index.html`
- `styles.css`
- `script.js`
- `content/`
- `assets/`
- `admin/`
- `netlify.toml`
- `README.md`

## Dépôt GitHub depuis le navigateur

1. Aller sur GitHub, puis créer un nouveau dépôt.
2. Nom conseillé : `procurex-site`.
3. Ne pas initialiser le dépôt avec un README, car le dossier en contient déjà un.
4. Ouvrir le dépôt vide, cliquer sur `Add file`, puis `Upload files`.
5. Glisser tout le contenu du dossier `PROCUREX_SITE_INSTITUTIONNEL_FINAL_20260626`, pas le dossier lui-même.
6. Message de commit conseillé : `Ajout du site dynamique PROCUREX`.
7. Valider avec `Commit changes`.

## Liaison avec Netlify

1. Dans Netlify, choisir `Add new site`, puis `Import an existing project`.
2. Choisir GitHub et autoriser Netlify à accéder au dépôt.
3. Sélectionner le dépôt `procurex-site`.
4. Paramètres de build :
   - Branch: `main`
   - Build command: laisser vide
   - Publish directory: `.`
5. Cliquer sur `Deploy`.

Après remplacement des fichiers, utiliser `Clear cache and deploy site` si Netlify affiche encore une ancienne version.

Le fichier `netlify.toml` contient déjà `publish = "."`, donc Netlify saura publier le dossier racine.

## Administration du contenu

Après déploiement :

1. Dans Netlify, activer Identity.
2. Activer Git Gateway.
3. Inviter l'adresse email de l'administrateur du site.
4. Ouvrir `https://votre-site.netlify.app/admin/`.
5. Se connecter, puis modifier les sections du site : accueil, preuves chiffrées, risques, expertise, méthode, offres, résultats, ressources, FAQ et contact.

Chaque modification validée dans l'administration crée une mise à jour dans GitHub, puis Netlify redéploie le site.

## Mise à jour future

Pour modifier le site sans passer par le CMS :

1. Modifier les fichiers du dépôt GitHub.
2. Faire un commit.
3. Netlify redéploie automatiquement après chaque push sur `main`.
