# Site PROCUREX sur Netlify

Cette version du site est conçue pour Netlify sans serveur applicatif. Le contenu principal est dans `content/site.json` et `content/resources.json`, puis affiché automatiquement par `script.js`.

## Publier le site

1. Déposez le dossier `procurex-site` sur Netlify, ou connectez-le à un dépôt Git.
2. Si Netlify demande un dossier de publication, indiquez `.` lorsque le dépôt contient directement les fichiers du site.
3. Redéployez le site après chaque changement manuel dans les fichiers.

Important : pour un déploiement manuel depuis le tableau de bord Netlify, glissez-déposez le dossier complet du site, pas seulement le fichier ZIP. Le ZIP reste utile pour transférer les fichiers, mais il faut l'extraire avant de déposer le dossier si Netlify ne l'extrait pas automatiquement.

## Activer l'édition depuis `/admin`

Pour modifier les textes et ajouter des ressources depuis le navigateur, connectez le site à un dépôt Git, puis activez dans Netlify :

1. Identity.
2. Git Gateway.
3. Invitations des utilisateurs autorisés.

Ensuite, ouvrez `https://votre-site.netlify.app/admin/`.

## Formulaire de contact

Le formulaire HTML est configuré pour Netlify Forms. Après redéploiement, les messages apparaîtront dans l'onglet Forms du tableau de bord Netlify.
