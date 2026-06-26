# PROCUREX International Consulting - Site web

Site vitrine dynamique léger pour PROCUREX International Consulting.

## Structure

- `index.html` : page principale du site.
- `styles.css` : design, responsive et mise en page.
- `script.js` : chargement dynamique des contenus et interactions.
- `content/site.json` : textes principaux du site.
- `content/resources.json` : ressources, prospectus et documents.
- `assets/` : logo, images, prospectus et fichiers téléchargeables.
- `admin/` : interface Decap CMS pour modifier le contenu depuis `/admin/`.
- `netlify.toml` : configuration Netlify.

## Déploiement Netlify depuis GitHub

Ce site ne nécessite pas de commande de build.

Paramètres recommandés dans Netlify :

- Build command : laisser vide.
- Publish directory : `.`
- Production branch : `main`

Après connexion à GitHub, chaque modification poussée sur la branche `main`
déclenchera un nouveau déploiement Netlify.

## Modification du contenu

Les textes modifiables sont dans :

- `content/site.json`
- `content/resources.json`

Après activation de Netlify Identity et Git Gateway, l'interface `/admin/`
permettra de modifier ces contenus depuis le navigateur.
