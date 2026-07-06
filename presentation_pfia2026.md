# Presentation PFIA 2026

## Diapo 1 - Titre

**Titre**  
Architecture ROS pour le déploiement de saisies diverses

**Contenu**  
Alessandro Tarsi, Mohamed Amine Mornissi, Émiland Garrabé1, Mahdi Khormashahi1, Stéphane Doncieux1  
ISIR, Sorbonne Université  
PFIA 2026  

![grasp_algo_y_franka_mug_scs_crop.gif](grasp_algo_y_franka_mug_scs_crop.gif)

**Speech**  
Bonjour à tous. Je suis Mohamed Amine Marnissi chercheur de l'equipe ACIMOV à l'ISIR. Aujourd'hui, je vais vous présenter notre travail sur une architecture ROS pour le déploiement de saisies diverses. 

## Diapo 2 - Problématique

**Titre**  
Problématique : rendre la saisie robotique robuste en conditions réelles

**Contenu**
- percevoir correctement l’objet
- estimer sa pose 6D
- choisir une prise adaptée
- planifier un mouvement sans collision

**Speech**  
La contribution principale de notre approche est de faire le lien entre la génération de prises en simulation et leur exécution réelle. Concrètement, nous proposons une architecture ROS qui estime la pose de l’objet, transforme les prises dans le repère du robot, vérifie les collisions, puis exécute la trajectoire sur le Franka.

## Diapo 3 - Contribution

**Titre**  
Contribution

**Contenu**  
Une architecture ROS qui connecte :
- génération de prises
- perception
- estimation de pose
- transformation des prises
- planification de mouvement
- exécution sur robot réel

**Speech**  
Pour répondre à ces difficultés, nous proposons une architecture ROS modulaire organisée en six blocs. Le premier bloc est la génération. Les prises sont générées hors-ligne avec Grasp-Algo-Y-6DoF à partir du modèle 3D de l’objet. Ensuite, pendant l’exécution réelle, le robot passe à la perception. La caméra RGB-D fournit les images et les nuages de points de la scène. À partir de ces données, le module suivant estime la pose 6D de l’objet, c’est-à-dire sa position et son orientation. Une fois cette pose connue, on peut faire la transformation : les prises générées dans le repère de l’objet sont projetées dans le repère global du robot. Ensuite, le module de planification choisit une prise réalisable et calcule une trajectoire sans collision. Enfin, le bloc exécution envoie la trajectoire au bras Franka pour réaliser la saisie. L’idée importante ici est que chaque bloc est indépendant. ROS permet de connecter ces modules dans une même chaîne, tout en gardant la possibilité de remplacer ou améliorer chaque partie séparément.

## Diapo 4 - Génération des prises hors-ligne

**Titre**  
Génération des prises hors-ligne

**Contenu**
- prises générées avec Grasp-Algo-Y-6dof
- entrée : maillage 3D de l’objet
- sortie : ensemble de prises 6D
- prises diverses, pas une seule prise
- score de robustesse pour chaque prise
- stockage dans un fichier YAML

**Speech**  
Cette première étape se fait hors-ligne, avant l’exécution sur le robot. À partir du modèle 3D de l’objet, nous utilisons Grasp-Algo-Y-6DoF pour générer plusieurs prises possibles autour de l’objet. L’objectif n’est pas de trouver une seule prise optimale, mais de construire une archive de prises différentes. Chaque prise est définie par une pose 6D dans le repère local de l’objet. Elle est aussi associée à un score de robustesse, qui indique à quel point cette prise est fiable en simulation. À la fin de cette phase, toutes les prises sont sauvegardées dans un fichier YAML. Ce fichier sera ensuite utilisé pendant l’exécution réelle pour choisir une prise adaptée à la position actuelle de l’objet.

## Diapo 5 - Perception et estimation de pose

**Titre**  
Perception et estimation de pose

**Contenu**
- caméra RealSense embarquée
- acquisition RGBD et nuage de points
- segmentation de l’objet cible
- estimation de la pose 6D
- fusion de plusieurs observations
- prise en compte des symétries si besoin

**Speech**  
Après la génération hors-ligne des prises, on passe maintenant à la phase réelle : il faut localiser l’objet dans la scène. Pour cela, le robot utilise une caméra RGB-D fixée sur son effecteur. Cette caméra fournit à la fois une image couleur et une information de profondeur, donc un nuage de points de la scène. Ensuite, nous utilisons Vision-System-X. La première étape consiste à segmenter l’objet cible dans l’image. C’est le rôle du module ISM, pour Instance Segmentation Model. Une fois l’objet isolé, le module PEM, pour Pose Estimation Model, estime sa pose 6D en comparant l’observation 3D avec le modèle 3D de l’objet. La sortie de cette étape est la pose de l’objet par rapport à la caméra. Cette pose est essentielle, parce qu’elle permet ensuite de replacer les prises générées hors-ligne dans la scène réelle.

## Diapo 6 - Transformation et sélection des prises

**Titre**  
Transformation et sélection des prises

**Contenu**
- projection des prises dans le repère du robot
- classement selon robustesse
- prise en compte de l’accessibilité
- élimination des prises non faisables
- choix d’une prise adaptée à la scène

**Speech**  
Une fois la pose de l’objet connue, on peut transformer les prises dans le repère du robot. À partir de là, elles deviennent exploitables dans la scène réelle. On les classe ensuite selon leur robustesse, mais aussi selon leur accessibilité.

## Diapo 7 - Planification et exécution

**Titre**  
Planification et exécution

**Contenu**
- définition d’une position de pré-saisie
- planification avec MoveIt
- approche finale en mouvement cartésien
- contrôle compliant
- fermeture de la pince
- remontée pour valider la saisie
- utilisation d’OctoMap + modèle 3D de l’objet

**Speech**  
Après la sélection de la prise, le robot planifie son mouvement. Il rejoint d’abord une position de pré-saisie, située un peu avant l’objet. Cette étape est planifiée avec MoveIt. Ensuite, l’approche finale se fait par mouvement cartésien, de manière plus contrôlée. Une fois la pince fermée, l’effecteur remonte pour vérifier que la saisie est bien réussie.

## Diapo 8 - Conclusion et perspectives

**Titre**  
Conclusion et perspectives

**Contenu**
- architecture ROS modulaire
- lien entre simulation et robot réel
- déploiement de prises diverses et robustes
- intégration perception + transformation + planification + exécution

**Perspectives**
- reconstruction d’objets
- génération de prises pour objets inconnus
- saisie en environnement plus ouvert

**Speech**  
Pour conclure, ce travail propose une architecture ROS qui relie des prises générées en simulation à leur exécution sur robot réel. L’idée clé est qu’une prise n’a de valeur que si l’on sait localiser l’objet, transformer la prise dans le bon repère, puis valider son exécution par la planification. La suite de ce travail est d’aller vers des objets inconnus, en reconstruisant d’abord leur modèle avant de générer les prises.
