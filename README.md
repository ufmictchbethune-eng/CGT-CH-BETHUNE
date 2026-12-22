# CGT CH Béthune/Beuvry

Source complète de l'application web unifiée.

## Utilisation quotidienne

Après publication sur GitHub Pages, ouvrez la page admin.html pour mettre à jour le site. Les contenus sont stockés dans public/content.json et les réglages partagés dans public/app-config.json; la page d'administration enregistre ces fichiers directement dans le dépôt GitHub.

## Organisation

- App.tsx et components/ contiennent l'application React complète : accueil, site syndical, planning, compteurs et outils.
- public/ contient les pages accessibles, les données modifiables, les images et le manifeste.
- public/admin.html réunit tous les écrans d'édition sur une seule page.
- .github/workflows/deploy.yml publie uniquement cette application à la racine du site.

Le dossier séparé de l'ancien Planning+ et ses pages intégrées dans une iframe ne sont plus utilisés.
