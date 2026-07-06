# Design Documentation — `index.html`

> Présentation PFIA 2026 — Architecture ROS pour le déploiement de saisies diverses  
> Thème : **Cyber / Rétro-Futuriste**

---

## 1. Vue d'ensemble

`index.html` est une présentation interactive en plein écran (fullscreen slideshow) construite en HTML/CSS/JavaScript pur. Elle adopte une esthétique **cyber/néon sombre** inspirée des interfaces HUD (Heads-Up Display) et terminaux scientifiques.

- **Nombre de slides** : 9
- **Langues** : Français 🇫🇷 / Anglais 🇬🇧 (bascule dynamique)
- **Thèmes** : Mode sombre (défaut) / Mode clair
- **Framework CSS** : Tailwind CSS (via CDN)
- **Icônes** : Font Awesome 6.4
- **Polices** : Google Fonts — `Inter` (texte) + `JetBrains Mono` (code/labels)

---

## 2. Palette de couleurs

### Mode Sombre (défaut)

| Variable CSS              | Valeur      | Usage                          |
|---------------------------|-------------|--------------------------------|
| `--cyber-bg`              | `#060913`   | Fond principal très sombre     |
| `--cyber-panel`           | `#0e1424`   | Fond des cartes / panneaux     |
| `--cyber-accent`          | `#00f2ff`   | Couleur principale (cyan néon) |
| `--cyber-accent-muted`    | `#005c66`   | Cyan atténué                   |
| `--cyber-orange`          | `#ff8800`   | Alertes, défis, problématiques |
| `--cyber-green`           | `#39ff14`   | Succès, exécution, statut OK   |
| `--cyber-border`          | `#1a263d`   | Bordures des cartes            |
| `--cyber-text`            | `#e2e8f0`   | Texte principal                |
| `--cyber-dim`             | `#94a3b8`   | Texte secondaire / labels      |

### Mode Clair

| Variable CSS              | Valeur      |
|---------------------------|-------------|
| `--cyber-bg`              | `#f8fafc`   |
| `--cyber-panel`           | `#ffffff`   |
| `--cyber-accent`          | `#0284c7`   |
| `--cyber-orange`          | `#ea580c`   |
| `--cyber-green`           | `#16a34a`   |
| `--cyber-border`          | `#cbd5e1`   |
| `--cyber-text`            | `#0f172a`   |
| `--cyber-dim`             | `#475569`   |

---

## 3. Typographie

| Usage                   | Police           | Poids utilisés                          |
|-------------------------|------------------|-----------------------------------------|
| Texte courant           | `Inter`          | 300, 400, 500, 600, 700, 800            |
| Labels, code, compteurs | `JetBrains Mono` | 400, 700                                |

### Échelle de taille (surchargée via Tailwind)

| Classe Tailwind | Taille réelle |
|-----------------|---------------|
| `text-xs`       | 1rem (16px)   |
| `text-sm`       | 1.125rem (18px)|
| `text-base`     | 1.25rem (20px)|
| `text-lg`       | 1.5rem (24px) |
| `text-xl`       | 1.75rem (28px)|
| `text-2xl`      | 2rem (32px)   |
| `text-3xl`      | 2.5rem (40px) |

> Les tailles sont augmentées par rapport aux défauts Tailwind pour garantir une bonne lisibilité en projection.

---

## 4. Structure de la page

```
<body>
├── <header>          ← Barre supérieure fixe
│   ├── Logo / titre  ← Indicateur "ROS // PFIA 2026"
│   ├── Barre de progression
│   └── Contrôles     ← Boutons Langue, Thème, Chrono, Notes
│
├── <main>            ← Zone centrale des slides
│   └── .slide × 9   ← Chaque diapositive (position absolute, transitions CSS)
│
└── <footer>          ← Barre inférieure fixe
    ├── Panel notes d'orateur (rétractable)
    └── Boutons navigation (Précédent / Suivant)
```

---

## 5. Effet visuel : Scanlines

Un effet **scanlines rétro-futuriste** est appliqué en surimpression sur toute la page via `body::before` :

```css
body::before {
    background: linear-gradient(
        rgba(18, 16, 16, 0) 50%,
        rgba(0, 0, 0, 0.15) 50%
    ), linear-gradient(
        90deg,
        rgba(255, 0, 0, 0.04),
        rgba(0, 255, 0, 0.01),
        rgba(0, 255, 0, 0.04)
    );
    opacity: 0.15;
    background-size: 100% 4px, 6px 100%;
    pointer-events: none; /* non interactif */
}
```

---

## 6. Animations CSS

| Nom de l'animation | Effet                                                   | Utilisée sur              |
|--------------------|---------------------------------------------------------|---------------------------|
| `pulse-cyan`       | Pulsation de la bordure cyan avec glow                  | `.glowing-panel`          |
| `laser-scan`       | Ligne laser qui descend de haut en bas en boucle        | `.laser-line` (Slide 9)   |
| `flow-line`        | Défilement d'un trait SVG en pointillés                 | `.anim-flow` (SVG)        |
| `active-step`      | Scale + brightness pour mettre en avant une étape       | `.step-active` (Slide 9)  |
| `animate-ping`     | Cercle pulsant (Tailwind built-in)                      | Indicateurs d'état        |
| `animate-bounce`   | Rebond (Tailwind built-in)                              | Icône robot (Slide 1)     |
| `animate-pulse`    | Opacité pulsante (Tailwind built-in)                    | Statuts RUNNING, ACTIVE   |

---

## 7. Transitions entre slides

Les slides sont superposées (`position: absolute`) et transitionnent par opacité + perspective 3D :

```css
.slide {
    opacity: 0;
    pointer-events: none;
    transform: scale(0.95) translateZ(-50px);
    transition: all 0.7s cubic-bezier(0.16, 1, 0.3, 1);
}

.slide.active {
    opacity: 1;
    pointer-events: auto;
    transform: scale(1) translateZ(0);
}
```

> La `perspective: 1200px` sur `.slide-container` donne un effet de profondeur 3D subtil à chaque changement.

---

## 8. Structure des slides

### Slide 1 — Titre
- **Layout** : 2 colonnes (7/12 texte + 5/12 GIF robot)
- **Contenu gauche** : badge PFIA, H1, auteurs, tags pipeline (Grasp-Algo-Y / Vision-System-X / Franka)
- **Contenu droit** : `grasp_algo_y_franka_mug_scs_crop.gif` dans un panneau avec statut RUNNING

### Slide 2 — Problématique
- **Layout** : 2 colonnes (7/12 + 5/12)
- **Contenu gauche** : 3 défis en liste (bordure orange gauche)
- **Contenu droit** : Diagramme SVG illustrant le problème d'alignement sim/réel

### Slide 3 — Contribution
- **Layout** : Grille 6 cartes (les 6 blocs du pipeline ROS)
- **Couleurs** : chaque bloc a une couleur thématique (cyan, bleu, indigo, violet, ambre, vert)

### Slide 4 — Génération hors-ligne
- **Layout** : 2 colonnes (6/12 + 6/12)
- **Contenu gauche** : 3 points clés (entrée/sortie, diversité, YAML)
- **Contenu droit** : 2 GIFs (`heatmap-.gif` + `multi_grasp-.gif`)

### Slide 5 — Perception et Pose
- **Layout** : 2 colonnes (6/12 + 6/12)
- **Contenu gauche** : pipeline Vision-System-X en 3 étapes (RGBD, ISM, PEM)
- **Contenu droit** : grille 12 colonnes — GIF principal + 3 miniatures (ISM, PEM, traitement)

### Slide 6 — Transformation et Sélection
- **Layout** : 2 colonnes (6/12 + 6/12)
- **Contenu gauche** : formule `T_robot_grasp = T_robot_camera × T_camera_object × T_object_grasp` + filtres
- **Contenu droit** : image `projection des graspes.png` (visualisation RViz)

### Slide 7 — Planification et Exécution
- **Layout** : 2 colonnes (5/12 GIF + 7/12 texte)
- **Contenu gauche** : `panda_bowl_1_crop.gif` dans un panneau avec badge PLANNING SAFE
- **Contenu droit** : 4 étapes (pré-saisie, approche fine, contrôle compliant, validation) + OctoMap

### Slide 8 — Conclusion et Perspectives
- **Layout** : 2 colonnes (6/12 + 6/12)
- **Contenu gauche** : Timeline animée A → B → C (Reconstruction / Génération / Objets inconnus)
- **Contenu droit** : Synthèse + tableau récapitulatif + message de clôture

---

## 9. Header (Barre supérieure)

```
[ ● ROS // PFIA 2026 ] ← [ ██████░░░░ AVANCEMENT ] → [ EN | ☀ | ⏱ 00:00 / 10:00 | NOTES ]
```

| Élément           | Fonction                                    |
|-------------------|---------------------------------------------|
| Indicateur ping   | `animate-ping` cyan, toujours visible       |
| Barre progression | `width` en % mis à jour à chaque slide      |
| Bouton Langue     | Bascule FR ↔ EN, change les classes HTML    |
| Bouton Thème      | Bascule dark ↔ light via classe `body.light`|
| Chronomètre       | Démarre au chargement, cible 10:00 minutes  |
| Bouton Notes      | Affiche/masque le panel script oral         |

---

## 10. Footer (Barre inférieure)

```
[ ← Précédent ]  [ Suivant → ]     Slide : 1 / 9 | Titre : ...     [ ← → Navigation Clavier ]
```

- **Panel notes** (rétractable, `max-h-0` → `max-h-48` via CSS) : affiche le script oral de la slide active
- **Raccourci `[N]`** : bascule la visibilité du panel notes

---

## 11. Interactivité JavaScript

### Navigation
| Action                      | Résultat             |
|-----------------------------|----------------------|
| `→` / `Espace` / `Entrée`   | Slide suivante       |
| `←`                         | Slide précédente     |
| `[N]`                       | Afficher/cacher notes|
| Clic sur une image          | Ouvre lightbox       |
| `Échap` (en lightbox)       | Ferme lightbox       |

### Fonctions principales

| Fonction              | Rôle                                                        |
|-----------------------|-------------------------------------------------------------|
| `updatePresentation()`| Met à jour slide active, barre de progression, titre, notes |
| `nextSlide()`         | Incrémente `currentSlide` et appelle `updatePresentation()` |
| `prevSlide()`         | Décrémente `currentSlide`                                   |
| `toggleLanguage()`    | Bascule `currentLang` + classe HTML `lang-fr`/`lang-en`     |
| `toggleTheme()`       | Bascule classe `light` sur `<body>` et `<html>`             |
| `toggleNotes()`       | Affiche/masque le panel speech via classes Tailwind         |
| `openImageModal(src)` | Affiche une image en plein écran (lightbox)                 |
| `closeImageModal()`   | Ferme la lightbox                                           |

### Timer
```javascript
setInterval(() => {
    secondsElapsed++;
    // Format MM:SS
    document.getElementById('time-spent').innerText = `${mins}:${secs}`;
}, 1000);
```

### Animation Slide 9 (timeline séquentielle)
```javascript
// Toutes les 3 secondes, active le step-bbox suivant (A→B→C→A→...)
setInterval(() => {
    if (currentSlide === 8) {
        activeBBoxStep = (activeBBoxStep % 3) + 1;
        // Reset + set active class
    }
}, 3000);
```

---

## 12. Système multilingue

La bascule de langue fonctionne via des classes CSS sur `<html>` :

```css
html.lang-en .lang-fr { display: none !important; }
html.lang-fr .lang-en { display: none !important; }
```

Chaque texte bilingue est structuré comme :
```html
<span class="lang-fr">Texte en français</span>
<span class="lang-en">Text in English</span>
```

Les scripts d'orateur sont dans un objet JS `speechScripts` avec les clés `fr` et `en`, indexés par numéro de slide (1 à 8).

---

## 13. Lightbox image

Toutes les images de la présentation sont cliquables au chargement (via `window.onload`) :

```javascript
document.querySelectorAll('img').forEach(img => {
    img.classList.add('cursor-pointer');
    img.addEventListener('click', (e) => {
        e.stopPropagation();
        openImageModal(img.src);
    });
});
```

La lightbox (`#image-modal`) est un overlay `fixed inset-0` avec `backdrop-blur-sm` et une ombre cyan sur l'image.

---

## 14. Médias utilisés

| Fichier                          | Slide | Type  | Description                          |
|----------------------------------|-------|-------|--------------------------------------|
| `grasp_algo_y_franka_mug_scs_crop.gif` | 1     | GIF   | Bras Franka saisissant une tasse     |
| `heatmap-.gif`                   | 4     | GIF   | Heatmap d'approche Grasp-Algo-Y           |
| `multi_grasp-.gif`               | 4     | GIF   | Archive de saisies diverses          |
| `vision_system_x_loop.gif`                 | 5     | GIF   | Boucle d'estimation de pose Vision-System-X   |
| `vis_ism.png`                    | 5     | Image | Segmentation ISM                     |
| `vis_pem.png`                    | 5     | Image | Estimation de pose PEM               |
| `image_proces.png`               | 5     | Image | Pipeline de traitement image         |
| `projection des graspes.png`     | 6     | Image | Projection des grasps dans RViz      |
| `panda_bowl_1_crop.gif`          | 7     | GIF   | Exécution trajectoire sur robot Panda|

---

## 15. Raccourcis clavier récapitulatifs

| Touche          | Action                   |
|-----------------|--------------------------|
| `→` / `Espace` / `Entrée` | Slide suivante |
| `←`             | Slide précédente         |
| `N`             | Afficher / cacher notes  |
| `Échap`         | Fermer la lightbox image |
