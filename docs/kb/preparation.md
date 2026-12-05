# Démarrage, outils à installer, prétraitement, phase linéaire commune

Choix du workflow, dépôts et modules à installer, WBPP et masters, phase linéaire commune (gradient, couleur).

Issu de l'ancienne fiche HTML `docs/pixinsight-workflow.html` (octobre 2026) ; sources dans `docs/sources.md`.

## Par où commencer
Installe d'abord les outils et dépôts, fais le prétraitement WBPP, puis suis le workflow qui correspond à tes filtres.

### Ce qui change entre large bande et narrowband
Les deux familles suivent le même squelette. Les points pleins marquent les trois différences : en narrowband, pas de BXT Correct Only ni de SPCC sur la palette, mais un LinearFit en option, une combinaison simple des canaux avant BXT (manuel RC Astro) et une palette au lieu de L + RGB.

## Outils à installer
Ajoute les dépôts via _Resources › Updates › Manage Repositories_ , puis _Check for Updates_. Les URL de dépôt des scripts gratuits sont listées plus bas.

**Icônes de process** : un fichier par workflow dans [workflows/](https://github.com/clodoweg/PixInsight/tree/main/docs/process-icons/workflows) (`Conteneurs-X` : chemin principal en conteneurs, options et icônes rapides rangées par phase, description courte sur chaque icône), ou le fichier de ta photo fabriqué par le préparateur. Dans PixInsight : clic droit sur l'espace de travail › _Process Icons_ › _Load Process Icons_. SPCC et SPFC sont configurés pour le QHY600 et les filtres Antlia V Pro. La plupart des scripts SetiAstro refusent le mode global : **glisse leur icône sur l'image**.  
**Notation** : **H** = Hα, **O** = OIII, **S** = SII ; les icônes attendent des masters nommés ainsi (sauf les valeurs de filtre MARS `Ha` et `OIII` dans MGC).

**PixInsight 1.9.5** : tous les dépôts de cette page servent une version 1.9.5. Après l'installation, lance _Process › Thread Performance Analysis_. Les solutions astrométriques créées en 1.9.5 ne sont pas lisibles par les versions précédentes. Nouveau process MLDenoise (réduction du bruit par IA, sur image linéaire après SPCC) : avis partagés, la fiche garde NoiseXTerminator. La base MARS DR2 (juin 2026) ajoute H et O (MGC). Modules disparus après un redémarrage : _Process › Modules › Install Modules_.

### RC Astro (licence)
Outil| Rôle| Quand  
---|---|---  
BlurXTerminator| Déconvolution, correction des étoiles (aberrations, tilt)| Linéaire, après le retrait du gradient  
NoiseXTerminator| Réduction du bruit| Linéaire, après BXT ; petite passe finale si besoin  
StarXTerminator| Séparation du fond et des étoiles| Galaxies : L en linéaire (_Unscreen_ décoché, sans image d'étoiles) ; RGB après MAS, sur l'image étirée (_Unscreen_ coché, crée RGB_stars) ; narrowband : en linéaire (_Unscreen_ décoché)  
  
Dépôt unique pour les trois outils : `https://www.rc-astro.com/PixInsight` . Ajoute-le, _Check for Updates_ , _Apply_ , puis **quitte complètement PixInsight** pour que l'installation se fasse. Licence : clé à molette au premier lancement.

### Modules natifs PixInsight
### Scripts et modules gratuits
Dépôts vérifiés sur les sites des auteurs en septembre 2026. Copie l'URL telle quelle, barre oblique finale comprise.

Outil| Auteur| Usage| Dépôt à ajouter  
---|---|---|---  
NarrowbandNormalizationModule (process)| Bill Blanshan & Mike Cranfield| Palettes SHO et HOO, équilibre des canaux| `https://www.cosmicphotons.com/pi-modules/narrowbandnormalization/`  
NBColourMapperScript| Mike Cranfield| Palettes narrowband sur mesure, avec aperçu| `https://www.cosmicphotons.com/pi-scripts/nbcolourmapper/`  
ImageBlendScript| Mike Cranfield| Mélanges : H dans RGB, étoiles, masques| `https://www.cosmicphotons.com/pi-scripts/imageblend/`  
StarReductionScript| Mike Cranfield (méthodes Bill Blanshan)| Réduction d'étoiles| `https://www.cosmicphotons.com/pi-scripts/starreduction/`  
ScreenStarsScript| Mike Cranfield| Réintégration des étoiles en mode screen| `https://www.cosmicphotons.com/pi-scripts/screenstars/`  
GeneralizedHyperbolicStretchModule (process)| Mike Cranfield & David Payne| Étirement GHS (dépôt utile seulement s'il manque dans ta version)| `https://www.ghsastro.co.uk/updates/`  
Statistical Stretch, Star Stretch, Halo-B-Gon, Automatic Continuum Subtraction, NB to RGB Star Combination, Perfect Palette Picker, Find BackgroundScripts| SetiAstro (Franklin Marek)| Étirement, étoiles, halos, continuum H, palettes, aperçu de fond automatique (SPCC). Dépôt de secours : https://raw.githubusercontent.com/setiastro/pixinsight-updates-194/main/| `https://updates.setiastro.com/`  
GraXpertModule (process)| DeepSkyForge (pont vers GraXpert)| RETIRÉ par DeepSkyForge (novembre 2026, règles CPD 1.0.2 de PixInsight) : plus installable ; un module déjà installé reste utilisable. Retrait du gradient par IA dans PixInsight. Nécessite le logiciel GraXpert installé. Garder la barre oblique finale.| `https://pixinsight.deepskyforge.com/update/graxpert-process/`  
PixInsight Toolbox (CombineHaWithRGB…)Scripts| Jürgen Terpe| Icône de test CombineHaWithRGB (H dans RGB)| `https://www.ideviceapps.de/PixInsight/Utilities/`  
VeraLux SuiteScript| Lucas Svaz (portage de VeraLux, Riccardo Paterniti)| (icône de test VeraLux_HMS supprimée)| `https://raw.githubusercontent.com/lucasssvaz/VeraLuxPorting/main/dist/`  
MK Star ReductionScript| M. H. Kim| (icône de test MKStarReduction supprimée)| Site de l'auteur : https://mhkastro.github.io/MKStarReduction/ (dépôt non vérifié)  
EZ Processing Suite (EZ Soft Stretch…)Scripts| Elveteek (darkarchon)| Option d'étirement Opt_EZ_Soft_Stretch (P4) ; v0.5 de janvier 2026, pour 1.8.8 à 1.9.9| `https://elveteek.ch/pixinsight-updates/ez-processing-suite/`  
CorrectMagentaStarsScript| Roberto Sartori & Edoardo Luca Radice| Étoiles magenta en SHO. Déjà livré avec PixInsight : Script › Utilities| Aucun dépôt à ajouter  
Foraxx dynamiqueFormule PixelMath| Communauté| Palette SHO dynamique| Aucun dépôt (formule à copier)

## Prétraitement
Seulement si tu repars des brutes : WBPP 3.1 donne un master par filtre, tous alignés.

avant tout étirement après étirement

1. #### Préparer les fichiers

     * Lights et calibrations avec le même gain, offset, température et format.
     * **Darks** de même durée et température que les lights, jamais calibrés avec les bias. **Flats** par filtre et par session, avec flat-darks (ou bias).
     * **Plusieurs nuits** : un dossier par nuit avec un mot-clé de groupement (`SESSION_2026-09-28`) pour associer chaque nuit à ses flats.
2. #### Charger et vérifier les groupes

_Script › Batch Processing › WeightedBatchPreprocessing_ , _Add Directory_ ; dans _Calibration_ , vérifie que chaque groupe de lights a son master dark et son master flat.

3. #### Réglages de calibration

- **Optimize dark frames** : Décoché (caméra refroidie, darks assortis).

Output pedestal
     _Automatic_.

- **Cosmetic correction** : Activée avec l'icône `CC_auto` (Hot sigma 2,2 à 3,0, Cold désactivé).

4. #### Réglages après calibration

Préréglage
     _Maximum quality_ (normalisation locale, PSF automatique).

Subframe weighting
     _PSF Signal Weight_.

Rejection
     _Auto_ ; _Large-scale pixel rejection_ High contre les satellites.

5. #### Drizzle, recadrage et astrométrie

- **Drizzle ×2** : Seulement si la FWHM est sous 2 pixels avec au moins 15 à 20 poses bien dithérées.

- **Drizzle ×1 (question de l'utilisateur, 4 décembre 2026 : scale 1, drop shrink 0,95 ; vérifié)** : position de l'éditeur (Juan Conejero, forum PixInsight) : le drizzle évite l'interpolation de l'alignement, « the only way to achieve optimal results in all cases, with undersampled and well-sampled data, with mosaiced and non-mosaiced data ». Donc drizzle ×1 conseillé même pour le CDK17 suréchantillonné, si les poses sont dithérées. Pas de gain de résolution à ce sampling (Fruchter et Hook : le drizzle ne recrée pas les détails effacés par l'optique) ; coût : temps, disque, un peu de SNR (forums). Drop shrink : 1,0 à scale 1 (forums) ; 0,9 « common starting point » (Chaotic Nebula) ; 0,95 entre les deux, sans effet visible attendu. Forums divisés (certains : pas de gain sur données suréchantillonnées, fond un peu moins bon).

- **Fast Integration (question de l'utilisateur, 4 décembre 2026)** : perd en qualité. Équipe PixInsight (annonce 1.8.9-2) : pas de pondération par la qualité, réjection sur des sous-groupes seulement ; pour de très grands lots. Forums : normalisation globale (pas de normalisation locale). À désactiver pour les images finales (L de NGC 1365 : 336 poses ; WBPP l'active tout seul au-delà de 150 poses par groupe d'après psf-guard : vérifier le seuil). Pour aller plus vite : couper la normalisation locale plutôt. Drop shrink à scale 1 : 1,0 conseillé (pleine couverture, pas de gain de résolution à attendre de 0,95).

- **Normalisation locale et gradient (question de l'utilisateur, 4 décembre 2026)** : chaque pose est ramenée au fond de la pose de référence de la normalisation : le gradient de cette pose se retrouve dans le master (déduction, non vérifiée), un seul gradient lisse, retiré ensuite par MGC / GradientCorrection. Gain : poses de nuits, lune et hauteurs différentes rendues cohérentes, meilleure réjection. Risques : référence voilée ou avec un reflet (choisir une pose propre, exemple NEOWISE de PixInsight) ; échelle trop petite sur une grande nébuleuse (garder 1024 ou plus, non vérifié). Galaxies : garder la normalisation locale.

- **Autocrop** : Activé.

- **Astrometric solution** : Activée (nécessaire à SPCC, SPFC et MGC).

6. #### Lancer et contrôler

     * _Run_ ; en cas d'erreur, lis le dossier _logs_.
     * Aucun master au fond collé à zéro ; cartes _rejection_high_ avec seulement satellites, avions et rayons cosmiques.
     * Résultat : un master par filtre, alignés, prêts pour la phase linéaire.
     * **Dépannage (journal de l'utilisateur, NGC 1365, 3 décembre 2026)** : registration presque toute en échec (« 0 star pair matches found », L : 1 image alignée sur 336 ; B, R, V, L 30 s : groupe sauté). Même les images de la nuit de la référence échouent : c'est l'image de référence (choisie en Auto) qui est en cause, pas les autres. Indice : 144 images rejetées avec un poids de 0,000, sur toutes les nuits : les poids sont relatifs, une image aberrante au poids énorme écrase les autres, et c'est elle que WBPP prend comme référence. À faire : ouvrir l'image de référence citée dans le journal, la retirer si elle est anormale, choisir à la main une bonne L de 180 s comme référence, relancer. La normalisation (locale ou non) passe après l'alignement : elle n'y est pour rien. Hypothèse de la fiche, non vérifiée.
     * **Deuxième journal (4 décembre 2026)** : autre référence choisie en Auto (_A2026-11-18_02-01-29_L_..._0081), même échec (1 L alignée sur 305 ; B, R, V, L 30 s : groupe sauté d'un coup). Deux références différentes, même résultat : la référence n'est sans doute PAS la cause (hypothèse du 3 décembre abandonnée). Pistes, non vérifiées : réglage de registration de WBPP (détection d'étoiles : étoiles très étalées du CDK17, 7 à 11 px ; essayer Detection scales 6 et Noise reduction 2), cache de WBPP (Purge cache), ou fichiers calibrés anormaux. Test : StarAlignment à la main sur deux L calibrées, lire le message d'erreur exact. Les darks L 30 s restent faux (Gain56_60s). Sélection des poses : 127 rejetées (critères), 30 sous le poids minimal 0,050.
     * **Troisième journal (5 décembre 2026)** : alignement réussi (B 128/128, L 304/304, R 211/215, V 125/126, L 30 s 108/108) ; 4 masters par filtre (normal, autocrop, drizzle_1x, drizzle_1x_autocrop). 5 poses non mesurées et 5 non alignées : ignorées, sans gravité. Astrometric solution en échec sur les 20 masters : sans conséquence pour les workflows (E03 Solver_auto résout les masters ouverts avec PPMXL en ligne, focale 2957,413 ; le solveur de WBPP a ses propres réglages, sans doute le catalogue local qui échouait déjà sur ce champ, hypothèse non vérifiée). Masters à ouvrir : les 4 `_drizzle_1x_autocrop` (B, L 180 s, R, V) ; ne pas ouvrir la L 30 s en même temps (deux L pour Renommer_auto). L 30 s calibrée avec Master_Dark_Gain56_60s : gain juste, durée fausse (dark de 30 s toujours à faire).
     * Deuxième journal : le groupe L 30 s (gain 56) a été calibré avec Master_Dark_Gain0_60s (autre gain, autre durée, sans bias) : WBPP associe les darks par durée la plus proche, pas par gain. Il faut un dark gain 56 de 30 s (ou ajouter le gain comme mot-clé de groupement).
     * **Repérer les poses avec erreur de suivi (question de l'utilisateur, 4 décembre 2026)** : sur les brutes, mais calibrées de préférence (sur des brutes non calibrées les pixels chauds faussent FWHM et Eccentricity).
         * Blink (débayérisé non, auto-STF) : défiler les poses, zoom 1:1 dans un coin : étoiles en trait ou doublées = erreur de suivi.
         * SubframeSelector (Process › ImageInspection) : mesurer, puis trier par Eccentricity et FWHM, regarder les graphes ; une pose au-dessus des autres sur les deux = suivi ou vent ; Eccentricity haute seule = étoiles ovales (suivi, ou optique si toutes les poses sont pareilles).
         * Repère (forums, non officiel) : Eccentricity ≤ 0,5 correcte, rejet au-delà d'environ 0,6 ; mieux : comparer à la médiane de la nuit (formule du type `Eccentricity < EccentricityMedian + 2*EccentricityMAD` ; exemple de la fiche, non vérifié). CDK17 suréchantillonné : FWHM en pixels élevée, Eccentricity fiable.
         * Dans WBPP : section Subframe Weighting / Frame selector (2026) ; le journal donne les poids : poses rejetées à 0,000 = à ouvrir.
         * Poses mauvaises : les déplacer dans un sous-dossier, pas les effacer.
         * Seuil fixe dans WBPP (capture de l'utilisateur, 4 décembre 2026) : fenêtre « Frame Selection Default Criteria » (appliquée quand le mode Interactive est désactivé) : cases FWHM, Eccentricity, PSF Signal Weight, Median, Stars, Custom, chacune avec < / > et une valeur. Eccentricity `<` 0,70 = rejet des poses à étoiles ovales. Piège : case cochée avec la valeur 0,000 = toutes les poses rejetées (Eccentricity < 0 impossible). Autre voie : expression d'approbation de SubframeSelector, puis WBPP sur les poses approuvées.

## Phase linéaire commune
Pour chaque master, avant toute combinaison et avant BXT.

1. #### Recadrage

En général inutile (Autocrop de WBPP). Sinon, même recadrage sur tous les masters.

2. #### Suppression du gradient

     * **MGC** avec MARS en priorité. Il demande une image résolue (ImageSolver) et calibrée en flux (SPFC) : pour le RGB, fais-le après ChannelCombination, juste avant SPCC.
     * Sinon **GradientCorrection** , ou **DBE** pour les grandes nébulosités.
     * GraXpert en alternative.
