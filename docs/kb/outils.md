# Fiches outils : réglages, méthode, symptômes, sources

Une fiche par outil (WBPP, MGC, SPCC, BXT, NXT, SXT, GHS, LRGBCombination, continuum, étoiles, finition…) : valeurs de l'icône (« À régler »), quoi changer selon le symptôme, puis méthode, paramètres détaillés et sources.

Issu de l'ancienne fiche HTML `docs/pixinsight-workflow.html` (octobre 2026) ; sources dans `docs/sources.md`.

## Paramètres des outils
Pour chaque outil, l'encadré **À régler** donne les valeurs à mettre (celles des icônes) et quoi changer si le résultat ne va pas. La méthode, les explications, les différences entre filtres et les sources sont repliées dans _Détails_. Ce sont des points de départ à ajuster à l'œil sur tes données. Clique sur une étiquette d'outil dans les workflows pour arriver directement à sa fiche.

### Prétraitement
#### WBPP (WeightedBatchPreprocessing)
**À régler :**

- **Préréglage** : Maximum quality
- **Cosmetic correction** : icône CC_auto (Hot sigma 2,5)
- **Pondération** : PSF Signal Weight
- **Local normalization** : activée
- **Rejection** : Auto
- **Drizzle** : non, sauf FWHM < 2 px et 15–20 poses dithérées

  * Un groupe de lights sans dark ou sans flat (onglet Calibration) → corrige avant Run.
  * Traînées de satellites → Large-scale pixel rejection (High) activé.

**Détails, explications et sources**

Méthode

1. Prépare les fichiers (mêmes réglages de caméra, darks de même durée et température, flats et flat-darks par filtre et par session).
2. Add Directory, puis vérifie dans l'onglet Calibration que chaque groupe de lights a son dark et son flat.
3. Règle les options ci-dessous, Run, puis contrôle le journal et les cartes de réjection. Détail pas à pas : `preparation.md`.

Paramètres

- **Version** : WBPP 3.1 (PixInsight 1.9.5)

- **Préréglage de qualité** : Maximum quality (défaut)

- **Output pedestal** : Automatic

- **Optimize dark frames** : Décoché (caméra refroidie, darks de même durée et température) ; ne calibre jamais les darks avec les bias

- **Cosmetic correction** : Icône CC_auto : Auto detect, Hot sigma 2,2 à 3,0, Cold désactivé

- **Caméra couleur** : CFA images coché, motif Auto, Debayer VNG

- **Subframe weighting** : PSF Signal Weight

- **Registration** : Référence Auto ; Distortion correction pour les grands champs

- **Local normalization** : Activée, référence : intégration des meilleures images

- **Rejection** : Auto ; sinon Percentile (moins de 10 images), Winsorized (plus de 10), ESD (grands lots)

- **Large-scale pixel rejection (High)** : Activé contre les satellites

- **Fast Integration** : Automatique dès 150 images par groupe ; à décocher pour l'intégration pondérée complète

- **Drizzle** : Par groupe : ×2 si FWHM < 2 px et 15 à 20 poses dithérées ; caméra couleur : drizzle CFA Scale 1, Drop shrink 1,0

- **Autocrop / Astrometric solution** : Activés

- **Grouping keywords** : Mot-clé de nuit (par ex. SESSION) si les flats changent d'une nuit à l'autre

#### FastBatchPreprocessing
**À régler :**

- **Quand** : centaines de poses courtes, machine modeste
- **Sinon** : utilise WBPP

**Détails, explications et sources**

Méthode

1. Alternative rapide à WBPP pour des centaines de poses courtes (couleur ou mono).
2. Charge brutes et calibrations, choisis le dossier de sortie, Run.

Paramètres

- **Quand l'utiliser** : Très gros volumes, poses courtes, machine modeste

- **Limites** : Moins d'options que WBPP (pondération, normalisation locale) : WBPP reste la référence pour la qualité

#### CosmeticCorrection
**À régler :**

- **Auto detect** : activé
- **Hot sigma** : 2,5 (L, R, G, B : 2,5–3,0 ; S, H, O : 2,2–2,5)
- **Cold sigma** : désactivé
- **CFA** : coché seulement en caméra couleur

  * Du vrai signal (petites étoiles) est modifié → remonte Hot sigma.

**Détails, explications et sources**

Méthode

1. Crée une icône de process réglée comme ci-dessous.
2. Dans WBPP, sélectionne cette icône comme modèle de correction cosmétique.

Paramètres

- **Use Auto detect** : Activé

- **Hot sigma** : 2,2 à 3,0 (Telescope Live : 2,2 à 2,5). Ne descends pas trop bas, sinon du vrai signal est modifié

- **Cold sigma** : 3,0, ou désactivé (Telescope Live le laisse à 0)

- **CFA** : Coché pour une caméra couleur

#### LinearPatternSubtraction (script)
**À régler :**

- **Quand** : E00 de tous les workflows : lignes résiduelles du capteur sur tous les masters ouverts
- **Une seule fois** : copie [LPS_UnClic.js](https://github.com/clodoweg/PixInsight/blob/main/docs/process-icons/scripts/LPS_UnClic.js) dans `src/scripts/clodoweg`
- **Ensuite** : masters seuls ouverts, glisse l'icône sur l'un d'eux : tous sont corrigés, sans dialogue
- **Préréglé** : lignes, Correct the entire image, Layers to remove 9, Rejection limit 3, Global rejection 5, zone de fond la plus sombre trouvée seule

  * Colonnes plutôt que lignes → `correctColumns = true`.
  * Artefacts → Ctrl+Z (script prévu pour les brutes).

**Détails, explications et sources**

Méthode

1. Script de Vicent Peris livré avec PixInsight (_Script › Pattern Correction_) ; il ouvre toujours son dialogue. LPS_UnClic.js appelle son moteur directement avec les réglages de l'icône et ferme les fenêtres de travail.
2. Prévu pour les brutes ; sur un master, seulement si un motif reste visible.

#### LocalNormalization
**À régler :**

- **Rien à régler** : WBPP s'en charge (Scale 1024)

**Détails, explications et sources**

Méthode

1. Géré automatiquement par WBPP : tu n'as normalement rien à lancer à la main.

Paramètres

- **Scale** : 1024 (défaut)

- **Référence** : Intégration des meilleures images (choix de WBPP)

Très utile quand les gradients varient d'une nuit à l'autre.

### Recadrage et gradient
#### DynamicCrop
**À régler :**

- **Cadre** : exclut les bords bruités, quelques dizaines de pixels de marge
- **Rotation** : 0
- **Autres masters** : même icône appliquée à tous
- **Icônes Opt_Crop_reference puis Opt_Crop_appliquer** (P1 options, tous les workflows, script Crop_commun.js) : Crop_ref = minimum pixel par pixel de toutes les images ouvertes (même calcul qu'ImageIntegration en combinaison Minimum sans normalisation ni rejet ; fait sur les vues car ImageIntegration demande des fichiers et des images de même type), affichée en STF auto, DynamicCrop ouvert ; cadre tracé et appliqué sur Crop_ref ; Crop_appliquer relit le dernier DynamicCrop de l'historique de Crop_ref (`view.processing`) et l'applique aux images de même taille (paramètres relatifs : même cadre), puis ferme Crop_ref. Après Renommer_auto, avant Combinaison_RGB et Solver_auto.

**Détails, explications et sources**

Méthode

1. Ouvre un master, trace le cadre en excluant les bords mal couverts.
2. Glisse le triangle du process sur la fenêtre de l'espace de travail pour créer une icône.
3. Applique cette icône à tous les autres masters : ils sont alignés, le recadrage est identique.

Paramètres

- **Rotation** : 0

- **Marge** : Quelques dizaines de pixels au-delà des bords bruités

#### MultiscaleGradientCorrection + MARS
**À régler :**

- **Couverture** : MARS DR2 : tout l'hémisphère nord en large bande, vers le sud jusqu'à −15° environ ; narrowband jusqu'à +75°. **Cible plus au sud** (« 0 reference image(s) available ») → GradientCorrection ou DBE à la place de SPFC + MGC (préparateur : choix du gradient).
- **Base MARS, une fois par ordinateur** : déclare tes fichiers `.xmars` (clé à molette › Add), puis dans chaque icône MGC : section MARS Database › **Default Files** , remplace l'icône (triangle) et enregistre tes icônes. Chaque instance garde sa propre liste : sans cela, « No MARS database files have been selected ».
- **Gradient scale** : 1024
- **Structure separation** : 3
- **Model smoothness** : 1,0
- **Filtre MARS** : L : Gray = L ; couleur : R, G, B ; H : Ha ; O : OIII
- **Show gradient model** : coché (exception à la règle « sorties de contrôle désactivées » : à décider par l'utilisateur, revue du 20 octobre 2026)

  * Gradient restant dans les coins → Gradient scale 512, puis 256.
  * Modèle qui ondule → Model smoothness 3 à 5.
  * Filtre S ou cible hors MARS → GradientCorrection ou DBE.

**Détails, explications et sources**

Méthode

1. Installe la base **MARS DR2** (fichiers .xmars, depuis le Software Distribution System de PixInsight ; l'exemple officiel charge « MARS DR2 » et « MARS-u DR1 ») : icône clé à molette du process, Add, puis choisis le fichier.
2. Sur l'image linéaire : ImageSolver, puis SpectrophotometricFluxCalibration (réglages : voir la fiche SPFC), puis MGC.
3. Coche Show gradient model et contrôle le modèle : il doit être lisse, sans structure de la nébuleuse.
4. Enchaîne avec SPCC (neutralisation du fond activée).

Paramètres

- **Gradient scale** : 1024 au départ ; 512 ou 256 si un gradient reste dans les coins (plus bas = plus agressif)

- **Structure separation** : 3 ; 1 ou 2 pour mieux corriger bords et coins

- **Model smoothness** : 1,0 ; 3 à 5 si le modèle ondule

- **Scale factors R/G/B** : 1,0

- **Show gradient model** : coché (exception à la règle « sorties de contrôle désactivées », à décider)

- **Use MARS database / filtres MARS** : Coché ; bandes MARS : Gray = L (image mono), Red = R, Green = G, Blue = B (image couleur) ; masters narrowband : Gray = Ha ou OIII (MARS DR2, icônes MGC_MARS_H et MGC_MARS_O)

- **Reference image** : Vide (la base MARS sert de référence)

#### GradientCorrection
**À régler :**

- **Tous les réglages** : défaut
- **Structure protection** : activé
- **Generate gradient model** : décoché (coché pour voir le modèle)

  * Gradient dans les coins → baisse Gradient scale.
  * Nébuleuse assombrie → monte Protection amount.
  * Zones claires autour des structures sombres → monte Low threshold (Chaotic Nebula ; la même page conseille aussi de monter Low tolerance : source contradictoire, pas de doc officielle).

**Détails, explications et sources**

Méthode

1. Pars des valeurs par défaut et génère le modèle de gradient pour le contrôler.
2. Ajuste selon les symptômes (ci-dessous), en gardant Structure protection activée.

Paramètres

- **Gradient scale** : Défaut ; baisser si un gradient reste dans les coins

- **Structure protection** : Activé

- **Protection threshold** : Plus bas = protège aussi les zones faibles de la nébuleuse

- **Protection amount** : Monter si la nébuleuse est assombrie

- **Low threshold** : monter si des zones claires apparaissent autour des structures sombres (Chaotic Nebula, page contradictoire : essayer aussi Low tolerance)

- **Bords nets dans le modèle** : Désactive temporairement la protection, baisse Scale et Smoothness, puis réactive

#### DBE (DynamicBackgroundExtraction)
**À régler :**

- **Samples per row** : 15 (10–20)
- **Tolerance** : 0,5
- **Smoothing factor** : 0,25
- **Correction** : Subtraction
- **Points** : seulement sur du fond vide, surtout vers les coins

  * Points rouges (rejetés) → Tolerance 1,0 à 1,5.
  * Champ nébuleux complexe → Smoothing 0,5 à 1,0.
  * Vignettage → Division.

**Détails, explications et sources**

Méthode

1. Clique sur l'image pour ouvrir DBE, puis Generate pour placer les points.
2. Supprime tous les points posés sur la nébuleuse, la galaxie ou une étoile brillante.
3. Ajoute des points à la main dans le fond de ciel vide, surtout vers les coins.
4. Exécute, contrôle le modèle, puis ferme-le.

Paramètres

- **Samples per row** : 10 à 20 (Jon Rista : 20 à 25 pour un capteur 4:3 ou 3:2)

- **Sample radius** : 10 à 50 selon l'échantillonnage

- **Tolerance** : 0,5 (défaut) ; monter à 1,0 à 1,5 si des points sont rejetés (rouges)

- **Shadows relaxation** : 3,0 (défaut) ; monter si des points sombres sont rejetés

- **Smoothing factor** : 0,25 (défaut) ; 0,5 à 1,0 pour les champs nébuleux complexes

- **Correction** : Subtraction pour la pollution lumineuse ; Division pour le vignettage

- **Normalize** : nrStellar le coche ; Jon Rista le décoche au début du workflow (avant la calibration couleur), cas de l'option DBE en P2 : divergence, préférer décoché avant SPCC

- **Discard background model** : Coché

- **Replace target image** : Coché

#### GraXpert (module DeepSkyForge, RETIRÉ en novembre 2026) — variantes dans les 5 workflows : Opt_GraXpert, R_Gradient_auto_graxpert_rapide, T_Turbo_debut_graxpert (GradientCorrection par défaut partout)
GRATUIT

**À régler :**

- **Correction** : Subtraction
- **Smoothing** : 0
- **Modèle IA** : le plus récent

  * Nébuleuse qui remplit le champ, modèle suspect → DBE.

**Détails, explications et sources**

Méthode

**ATTENTION (revue du 21 novembre 2026) : le process GraXpert pour PixInsight est RETIRÉ par DeepSkyForge** (README du dépôt GitHub DeepSkyForge/GraXpert4PixInsight, modifié le 15 novembre 2026 : « The GraXpert process for PixInsight has been withdrawn to comply with PixInsight's Certified PixInsight Developer Program Rules version 1.0.2, specifically Rule 5.5 », qui interdit au code signé de lancer des composants d'autres logiciels d'astrophoto). Le dépôt de mise à jour redirige vers une autre page (302) : plus de mise à jour ni de nouvelle installation. Un module déjà installé continue de fonctionner d'après des utilisateurs (forum, non vérifié). Aucun remplaçant annoncé. Repli : GradientCorrection / MGC + MARS dans PixInsight, ou l'application GraXpert seule (hors PixInsight).

1. Installe l'application GraXpert (4.0.0 ou plus exigé par le module 3.1.0) sur ta machine, puis le module via son dépôt (https://pixinsight.deepskyforge.com/update/graxpert-process/). Paramètres d'icône lus dans le module (GraXpert-pxm.dll, octobre 2026) : backgroundExtraction, smoothing, correction, createBackground, denoising, deconvolution, replaceImage, backgroundExtractionAIModel. Version de l'instance (256) non vérifiée.
2. Lance le process sur l'image linéaire, contrôle le modèle de fond.

Paramètres

- **Correction** : Subtraction ; Division seulement pour un vignettage ou un gradient très fort

- **Smoothing** : 0,0 (défaut) : flou du modèle IA (sigma 20 × s sur une grille de 240 px, plus un flou sigma 3 toujours appliqué). Benchmark du 5 décembre 2026 (`docs/benchmark/graxpert-2026-12-05.md`, code GraXpert 4 lu, IA simulée parfaite) : 0 laisse le moins de reste (lueur locale 3,5 % à s = 0 contre 16 % à 0,5) ; 0,1-0,2 seulement si le modèle creuse autour de la galaxie. Résolution du modèle trop faible pour un gradient étroit (bande de bord : ~10 % de reste) : GradientCorrection, MGC ou DBE.

- **Sample-Free Background Extraction** (module récent, GraXpert 4) : identifiant `backgroundExtractionSampleFree` (lu par l'utilisateur avec toSource, 5 décembre 2026 ; défaut false dans une instance neuve, mais coché sur sa capture) : mis à `false` dans Opt_GraXpert et Gradient_auto.js (6 workflows). Autres identifiants : sampleFreeScale, sampleFreeSmoothing, sampleFreeProtect, sampleFreeProtectThreshold, sampleFreeProtectAmount, sampleFreeSimplify, sampleFreeSimplifyPolynomial, sampleFreeDownSample, backgroundExtractionAIModel, correction, disableGPU, showLogs, appPath, batchSize. Benchmark (`docs/benchmark/graxpert-2026-12-05.md`) : avec scale 5 il retire 30 à 35 % du signal faible (halos) ; si utilisé : Scale 10, Smoothing 1, Simplified décoché ; Structure protection sans effet sur données linéaires.

- **Modèle IA** : Dernière version disponible. Ni les icônes ni Gradient_auto.js ne fixent `backgroundExtractionAIModel` : le modèle par défaut du module installé est pris (non vérifié dans le module). Version : toujours le module installé sur le PC (le script crée `new GraXpert` ; l'icône est relue par le module installé) ; mise à jour par Resources > Updates (dépôt DeepSkyForge) et dans l'application GraXpert.

### Couleur et astrométrie
#### ChannelCombination
**À régler :**

- **Couleur** : R = R, G = G, B = B
- **SHO** : R = S, G = H, B = O
- **HOO** : R = H, G = O, B = O

**Détails, explications et sources**

Méthode

1. Espace de couleur RGB, assigne une image par canal, puis clique sur le rond bleu (application globale).

Paramètres

- **RGB naturel** : R = R, G = G, B = B

- **SHO (pour NarrowbandNormalization)** : R = S, G = H, B = O

- **HOO** : R = H, G = O, B = O

- **CIE L*a*b*** : Pour remplacer L : L = ta luminance, a et b issus du RGB (ChannelExtraction en L*a*b*)

#### LinearFit
**À régler :**

- **Référence** : H
- **Appliquer sur** : O et S
- **Reject low / high** : défaut

  * En RGB → inutile, SPCC équilibre déjà.

**Détails, explications et sources**

Méthode

1. Choisis le canal de référence, puis applique LinearFit à chacun des autres canaux.
2. À faire après le retrait du gradient, avant de combiner ou d'étirer.

Paramètres

- **Reference image** : H en narrowband (theAstroShed) ; certains préfèrent le canal le plus faible

- **Reject low / high** : Valeurs par défaut

#### ImageSolver

> **Depuis le 6 novembre 2026 (demande de l'utilisateur : « je veux utiliser ern local C:\GAIA\DR3SP »)** : catalogue LOCAL Gaia DR3/SP dans toutes les icônes ImageSolver, Solver_auto, ImageSolver_seul et les conteneurs (5 workflows) : `solver_catalogMode = 3` (LocalXPSDServer), `solver_catalog = GaiaDR3SP_XPSD`, magnitude fixe 15 gardée, `solver_vizierServer = https://vizier.idia.ac.za/` (inutilisé en local ; pour un retour en ligne avec PPMXL). Code ImageSolverEngine.js : hors mode Automatic, le catalogue est `solver_catalog`, la magnitude `solver_magnitude` ; la classe GaiaDR3SPXPSDCatalog (AstronomicalCatalogs.jsh) interroge le process Gaia en DataRelease_3_SP : les fichiers de C:\GAIA\DR3SP doivent être déclarés dans les préférences du process Gaia (les mêmes que pour SPFC et SPCC). Le texte ci-dessous (en ligne Gaia DR2, puis Harvard) est l'historique.
>
> Catalogue des icônes ImageSolver, Solver_auto, ImageSolver_seul (demande de l'utilisateur, 18 octobre 2026) : EN LIGNE Gaia DR2 (VizieR), magnitude limite FIXE 15 (solver_catalogMode = 1, solver_catalog = GaiaDR2, solver_autoMagnitude = false, solver_magnitude = 15). Raison : échec avec le catalogue automatique sur la base Gaia DR3 locale (10 étoiles de catalogue dans le champ contre plus de 500 détectées) ; réussite avec le catalogue en ligne. Code ImageSolverEngine.js : en mode « Automatic catalog », la magnitude est TOUJOURS recalculée (la case Automatic limit magnitude ne compte pas) et la base locale XPSD est prise si elle existe. La base locale Gaia DR3 (XPSD) de l'utilisateur est probablement incomplète (non vérifié : liste des fichiers dans Process › Gaia). Le local reste utile : rapide, sans internet, sans dépendre de VizieR ; SPFC et SPCC utilisent de toute façon la base locale Gaia DR3/SP (autre base).
>
> Serveur VizieR (demande de l'utilisateur, 6 novembre 2026 : « oui chage vers harbard pour tout ») : `solver_vizierServer = https://vizier.cfa.harvard.edu/vizier/` (miroir de Harvard, liste des miroirs d'AstronomicalCatalogs.jsh) dans toutes les icônes ImageSolver des 5 workflows, au lieu de Strasbourg (CDS), en panne début novembre 2026 (« Failed to connect to vizier.cds.unistra.fr port 443 », constat de l'utilisateur ; forums). Test du 6 novembre 2026 (requêtes VizieR, rayon 0,5°, vers −48,7° et +41°) : **Harvard ne sert plus Gaia DR2 ni Gaia DR3** (réponse vide : erreur ImageSolver « too short response », constat de l'utilisateur) ; Tycho-2 seulement. **Afrique du Sud (IDIA), adresse https://vizier.idia.ac.za/ (sans /vizier/)** : Gaia DR3 (I/355), PPMXL, UCAC3, USNO-B1 répondent, Gaia DR2 vide. ImageSolver (AstronomicalCatalogs.jsh, version 1.9.4) n'a pas de Gaia DR3 en ligne : en ligne il reste PPMXL ou UCAC3 sur IDIA ; sinon base locale Gaia DR3/SP (XPSD, déjà utilisée par SPFC et SPCC ; catalogue `GaiaDR3SP_XPSD`). Choix à faire par l'utilisateur.

**À régler :**

- **Icônes** : E03 `Solver_auto` (toutes les images ouvertes, Apply Global) ou `ImageSolver` (glissée sur une image)
- **Préréglé** : date 2020-01-01 ajoutée si absente ; focale 2 939 mm, pixel 3,76 µm (0,264″/px) ; Gaia DR3 local ; correction de distorsion
- **Quand** : avant SPFC, MGC et SPCC ; après toute combinaison (une image combinée n'a pas de solution)

  * Pas de coordonnées dans l'en-tête → ImageSolver depuis le menu Script, Search.
  * Master en bin 2 → `metadata_xpixsz = 7.52` dans l'icône.
  * Jamais dans un conteneur glissé sur une image : conteneurs avec Solver_auto en Apply Global.

**Détails, explications et sources**

Méthode

1. Scripts de la fiche (ImageSolver_Date.js, GC_Solver_auto.js) : ils ajoutent la date si elle manque puis lancent le moteur d'ImageSolver avec les réglages du matériel ; coordonnées et date viennent de chaque image.
2. 1.9.5 : distorsion _Recursive surface splines_ , plus précise.

#### SPCC (SpectrophotometricColorCalibration)
**À régler :**

- **White reference** : Average Spiral Galaxy
- **QE curve** : Sony IMX411/455/461/533/571
- **Filtres** : Antlia V Pro R, G, B
- **Background neutralization** : activé, limites −2,80 / +2,00
- **Catalogue** : Gaia DR3/SP
- **Generate graphs** : décoché (coché pour contrôler)

  * Nébuleuse qui remplit le champ → script Find Background, puis Region of Interest › From Preview.
  * Palette SHO/HOO → pas de SPCC.

**Détails, explications et sources**

Méthode

1. Choisis capteur et filtres.
2. **Fond de référence** , trois possibilités :
     * **Automatique, sans rien faire** : sans vue de référence ni _Region of Interest_ , SPCC prend l'image entière. Les limites, en écarts-types autour de la médiane, écartent étoiles et nébuleuse. Suffisant après le retrait du gradient sur une galaxie ou un champ avec du ciel libre.
     * **Automatique, par script** : sur un champ rempli de nébuleuse, lance _Script › SetiAstro › Find Background_ (dépôt https://updates.setiastro.com/). Il crée un aperçu nommé _Background_ ; dans SPCC, coche _Region of Interest_ puis _From Preview_. Autre solution : baisser la limite haute.
     * **Manuel** : crée une petite preview sur du fond vide et choisis-la de la même façon.
3. Apply, puis vérifie que le fond est gris neutre.
4. Coche Generate graphs et vérifie que les étoiles suivent bien les droites.

Paramètres

- **White reference** : Average Spiral Galaxy

- **QE curve** : Ton capteur (ex. Sony IMX571) ; Ideal QE si absent

- **Filters (mono)** : Ton jeu RGB (Astronomik, Baader, Antlia, Chroma…)

- **Filters (couleur)** : Filtres Bayer de ta caméra

- **Narrowband filters mode** : Pour une image composée de filtres étroits (longueurs d'onde et bandes passantes)

- **Catalogue** : Gaia DR3/SP

- **Background neutralization** : Activé ; référence = image entière (défaut de l'icône) ou aperçu de fond (script Find Background ou preview manuelle) ; limites basse et haute −2,80 et +2,00 en écarts-types (valeurs par défaut)

- **Generate graphs** : décoché dans l'icône (préférence de l'utilisateur) ; coché seulement pour contrôler

#### SPFC (SpectrophotometricFluxCalibration)
**À régler :**

- **QE curve** : Sony IMX411/455/461/533/571
- **L** : Gray filter = Antlia L
- **RGB combiné** : Red/Green/Blue = Antlia R, G, B
- **H / O / S** : Narrowband mode : 656,3 / 500,7 / 672,4 nm, 3 nm
- **Catalog** : Gaia DR3/SP, Automatic limit magnitude coché

  * Prêt dans le fichier 04 (icônes QHY600_Antlia).

**Détails, explications et sources**

Méthode

1. Prérequis : image **linéaire** , gradient non encore retiré, **résolue** (ImageSolver ou WBPP), base Gaia DR3/SP installée.
2. Ouvre _Process › ColorCalibration › SpectrophotometricFluxCalibration_ et règle capteur, filtres et catalogue (ci-dessous).
3. Applique sur l'image. Elle ne change pas visuellement : SPFC écrit seulement dans le fichier les métadonnées de flux que MGC lit ensuite.
4. Enchaîne directement avec MGC, puis SPCC avec **les mêmes filtres** que dans SPFC.

Paramètres

- **QE curve** : Ton capteur s'il est dans la liste ; sinon _Ideal QE curve_ (défaut), qui suppose une sensibilité égale à toutes les longueurs d'onde

- **Gray filter (image mono)** : Le filtre du master : courbe mesurée de ton filtre si elle est dans la liste (par ex. Astronomik L-2 pour L), sinon une bande plate définie par longueur d'onde et bande passante

- **Red / Green / Blue filter (image couleur)** : Pour un RGB combiné : tes filtres R, G, B. Pour une caméra couleur : les filtres Bayer de ton capteur (par ex. _Sony Color Sensor R/G/B-UVIRcut_). Le Gray filter est alors ignoré

- **Narrowband mode** : Coché pour un master H, O ou S : longueur d'onde 656,3 / 500,7 / 672,4 nm et bande passante de ton filtre (3, 5, 7 nm…)

- **Catalog** : Gaia DR3/SP

- **Automatic limit magnitude** : Coché

- **Détection des étoiles (PSF)** : Valeurs par défaut : PSF type Auto, saturation threshold 0,75 relatif

- **Generate graphs / star maps** : Optionnels (décochés par défaut)

### RC Astro
#### BlurXTerminator
**À régler :**

- **Passe 1 (avant SPCC)** : Correct Only coché
- **Sharpen Stars** : 0,25
- **Adjust Star Halos** : 0
- **Sharpen Nonstellar** : L et H 0,50 (0,80 avant le 20 octobre 2026, voir benchmark-bxt.md) ; narrowband 0,60 ; RGB 0,50
- **Automatic PSF** : coché

  * Vers ou pores à 100 % → baisse Sharpen Nonstellar.
  * Halos sombres autour des étoiles → baisse Sharpen Stars ou monte Halos.
  * FWHM au-delà de ~2,1″ au CDK17 en bin 1 (> 8 px) → bin 2 ou réduction ×0,5 avant BXT.

**Détails, explications et sources**

Méthode

1. Passe 1, avant SPCC : Correct Only sur le RGB combiné.
2. Passe 2, après SPCC : réglages ci-dessous.
3. Toujours en linéaire, avant NXT et SXT ; jamais deux fois.

Paramètres

- **Sharpen Stars** : 0 à 0,5 (0,25) ; trop haut : halos sombres.

- **Adjust Star Halos** : 0 (−0,5 à +0,5).

- **Sharpen Nonstellar** : L et H 0,50, narrowband 0,60, RGB 0,50 ; vers ou cordes à 400 % : 0,40 ; galaxie résolue en étoiles : 0,30.

- **Automatic PSF** : Coché. PSF manuelle : 8 px au maximum ; au CDK17 en bin 1 (0,264″/px), une FWHM au-delà de 2,1″ demande bin 2 ou une réduction ×0,5.

#### NoiseXTerminator
**À régler :**

- **Denoise** : L et H 0,60 ; O et S 0,75 ; RGB 0,80 ; passe finale 0,40 (NXT_final, image sans étoiles) ; galaxies : toute dernière passe 0,25 sur l'image finie avec étoiles (NXT_dernier)
- **Iterations** : 1
- **Séparations** : décochées

  * Aspect plastique → baisse Denoise.
  * Master très bruité → 2 itérations.
  * Taches de couleur restantes (image couleur) → Color separation, Denoise color plus haut.

**Détails, explications et sources**

Méthode

1. Toujours après BXT ; une passe principale (linéaire ou étirée, NXT fonctionne dans les deux cas), une passe finale légère si besoin.

Paramètres

- **Denoise** : 0 à 1 ; L et H 0,60, O et S 0,75, RGB 0,80, finale 0,40.

- **Iterations** : 1 ; 2 sur un master très bruité.

- **Color / frequency separation** : Décochées ; color separation pour des taches de couleur restantes (image couleur).

#### StarXTerminator
**À régler :**

- **Generate star image** : coché
- **Unscreen stars** : coché sur image étirée (galaxies : RGB après MAS, SXT_RGB_etire) ; décoché en linéaire (L des galaxies, SXT_L_lineaire ; narrowband)
- **Large overlap** : décoché
- **AI** : AI11, version complète

  * Quadrillage dans l'image sans étoiles → Large overlap.
  * Cœur de galaxie retiré → masque noir sur le cœur.

**Détails, explications et sources**

Méthode

1. Galaxies : L en linéaire (SXT_L_lineaire ; image d'étoiles L_stars gardée depuis le 3 décembre 2026, pour Etoiles_L) ; RGB étiré par MAS avec ses étoiles, puis SXT_RGB_etire (Unscreen coché) : RGB_stars sort déjà étirée, remise à la fin (Etoiles_screen).
2. Narrowband : le plus tôt possible en linéaire, après BXT (RC Astro) ; étire ensuite fond et étoiles séparément.
3. Recombinaison en mode screen à la fin.

Paramètres

- **AI version** : AI11, en version complète de préférence (meilleurs résultats). _Lite_ : environ 75 % de mémoire en moins. _Lite.nonoise_ : bien plus rapide, mais sans reconstitution du bruit dans les zones d'où les étoiles sont retirées (notes de version AI11).

- **Generate star image** : Coché : crée l'image d'étoiles en plus de l'image sans étoiles.

- **Unscreen stars** : **Décoché** sur une image linéaire : l'image d'étoiles est alors l'original moins l'image sans étoiles (simple soustraction), la meilleure méthode en linéaire. Coché seulement sur une image déjà étirée : l'extraction « unscreen » permet ensuite une recombinaison en screen exacte.

- **Large overlap** : Décoché : recouvrement des tuiles de 20 %. Coché : 50 %, environ trois fois plus lent (RC Astro). Seulement si un quadrillage apparaît dans l'image sans étoiles ; Evan Tsai signale qu'il peut parfois créer d'autres artefacts.

- **Linear** : Case supprimée depuis AI11 : SXT détecte seul si l'image est linéaire ou étirée.

- **Remove stars / spikes / aureoles / reflections** : Paramètres de l'instance, tous cochés dans les icônes (reflections était décoché dans l'instance de référence ; coché à la demande de l'utilisateur, sans effet constaté sur le grand reflet d'une étoile brillante). RC Astro ne les documente pas publiquement.

- **Masque** : Les zones noires d'un masque sont protégées du retrait : utile si SXT prend le cœur compact d'une galaxie pour une étoile. Depuis la 2.2.0, ces zones n'apparaissent plus dans l'image d'étoiles (images sans étoiles et d'étoiles cohérentes).

- **Recombinaison** : Après étirement séparé des deux images, en mode screen dans PixelMath : `~((~starless) * (~stars))`.

### Étirement
#### GeneralizedHyperbolicStretch (GHS)
**À régler :**

- **1er étirement** : SP sur le fond ou le signal faible, b = 10, Stretch factor ≈ 5,5 (fond linéaire à 0,002) jusqu'au pic à 0,25
- **Passes suivantes** : b = 4, Stretch factor 1 à 2, SP sur la zone plate au-dessus du fond (0,30–0,45), HP 0,9, LP 0
- **Fond** : b = 10, SP = fond − 0,03, HP = SP, Stretch factor ≈ 1 jusqu'au fond vers 0,12–0,14
- **Couleur** : Colour mode, clip RGBBlend
- **Image** : sans étoiles seulement (étoiles : Star Stretch)

  * Cœur brillant qui sature → baisse HP.
  * Fond trop sombre, bouché → monte LP.
  * Fond bruité qui monte → SP trop bas : remonte-le.
  * Pas à pas : affiner SP, LP et HP.

**Détails, explications et sources**

Méthode

1. Premier étirement : SP sur le signal faible, Local intensity (b) vers 10, puis monte Stretch factor jusqu'à un pic d'histogramme vers 0,20 à 0,25.
2. Passes suivantes : ajoute du contraste là où l'image est plate, avec b entre 3 et 5. HP empêche les zones brillantes de saturer, LP empêche le fond de se boucher.
3. Fond trop clair : assombris-le sans rien écrêter grâce à la technique HP = SP.

Paramètres

- **Transformation type** : Generalized Hyperbolic

- **Stretch factor (ln(D+1))** : 0 à 20 ; 0 = aucun effet. ≈ 3 à 6 au 1er étirement, 1 à 2 en contraste, ≈ 1 pour le fond (tableau)

- **Local intensity (b)** : ≈ 10 au premier étirement, 3 à 5 ensuite

- **Symmetry point (SP)** : Clic sur la zone à contraster, Send to SP, puis affiner jusqu'à l'histogramme le plus large

- **Protect shadows (LP)** : 0 au départ ; monter vers le niveau du fond s'il devient trop sombre (jamais au-dessus de SP)

- **Protect highlights (HP)** : 1 au départ ; baisser vers le niveau du cœur brillant jusqu'à ce qu'il ne sature plus (jamais sous SP)

- **Colour mode** : Colour pour une image couleur, avec la clip mode RGBBlend

#### Statistical Stretch (SetiAstro)
GRATUIT

**À régler :**

- **Target Median** : 0,25 (0,10 pour une cible compacte)
- **Blackpoint Sigma** : 5,0
- **Linked Stretch** : coché
- **Tout le reste** : défaut (Normalize, Luma Only, HDR décochés ; Curves Boost 0)

  * Ensuite, avec 0,25 : passe GHS_3_fond (étape Fond de GHS) pour ramener le fond vers 0,12–0,14. Avec 0,10 : rien à faire.
  * Galaxies : option seulement, à la place de MAS sur le RGB (L est étirée par les GHS) ; puis GHS_3_fond, avant LRGBCombination.
  * Fond trop clair → baisse Target Median (le fond suit la médiane cible). Ombres trop dures ou pixels coupés → monte Blackpoint Sigma (code v2.3 relu le 20 octobre 2026).
  * Images à combiner → même Target Median pour toutes.

**Détails, explications et sources**

Méthode

1. Point noir = médiane − Blackpoint Sigma × 1,4826 × MAD, puis une fonction de transfert amène la médiane sur Target Median.
2. Dans les conteneurs rapides, l'icône l'applique sans dialogue (openDialogbox false).

Paramètres

- **Target Median** : 0,25 (0,10 pour une cible compacte) ; même valeur pour toutes les images à combiner.

- **Blackpoint Sigma** : 5 ; point noir = médiane − sigma × 1,4826 × MAD, puis la médiane est ramenée sur Target Median : plus haut = point noir plus bas, moins de pixels coupés, ombres plus claires ; plus bas = ombres plus sombres (code statisticalstretch.js v2.3 relu le 20 octobre 2026 ; l'ancienne phrase « plus haut = fond plus sombre » était fausse).

- **Linked Stretch** : Coché : garde l'équilibre de SPCC. Décoché : canal par canal (narrowband).

- **Luma Only, Normalize, HDR Compress, Curves Boost** : Décochés / 0 dans les icônes.

### Combinaison
#### LRGBCombination
**À régler :**

- **Canaux** : seul L coché
- **Lightness** : 0,5
- **Saturation** : 0,5 dans les galaxies (= valeur par défaut, chroma inchangée ; plus bas = plus saturé, MTF sur la chroma CIE Lch, code PCL)
- **Chrominance noise reduction** : coché

  * Couleurs délavées → L trop claire : étire-la moins.

**Détails, explications et sources**

Méthode

1. Prépare L et RGB étirés SANS étoiles (galaxies : L par SXT_L_lineaire puis GHS, RGB par MAS puis SXT_RGB_etire), avec des niveaux de fond et une médiane proches : même méthode pour les deux, y compris GHS_3_fond (fond 0,12–0,14) passé sur L et sur RGB avant la combinaison.
2. Dans le process : décoche R, G et B, coche L et choisis ta luminance.
3. Glisse le triangle sur l'image RGB.

Paramètres

- **Channel weights** : 1

- **Lightness** : 0,5 (défaut)

- **Saturation** : 0,5 dans les icônes LRGB_ajout_L (= valeur par défaut, chroma inchangée ; plus bas = plus saturé, ex. 0,40 si couleurs ternes)

- **Chrominance noise reduction** : coché dans l'icône (décoché par défaut dans le process) ; 4 couches retirées, 2 protégées (valeurs par défaut, code PCL relu le 20 octobre 2026)

#### NBRGBCombination (script)
**À régler :**

- **RGB** : ton image, bande ≈ 100 nm
- **R Channel** : H, bande 3 nm
- **Scale** : 1,2

  * H trop discret → Scale 3 à 5.

**Détails, explications et sources**

Méthode

1. Menu Script › Utilities › NBRGBCombination (script livré avec PixInsight).
2. Choisis l'image RGB et sa bande passante, puis l'image narrowband de chaque canal concerné et la bande passante de son filtre.
3. Compare avec les boutons d'aperçu RGB et NBRGB, ajuste Scale, puis applique. Compare aussi avec la soustraction du continuum en PixelMath.

Paramètres

- **RGB** : Ton image RGB et sa bande passante : ≈ 100 nm pour un filtre R mono (Chroma R : 600 à 700 nm) ; un tutoriel utilise 200 nm pour un capteur couleur

- **R Channel** : Image H et bande passante de ton filtre (3, 5, 7 nm…)

- **G / B Channel** : Image O et sa bande passante, si tu l'injectes

- **Scale** : 1,2 (défaut) ; jusqu'à 3 à 5 pour faire ressortir un H faible

#### Automatic Continuum Subtraction (SetiAstro)
GRATUIT

**À régler :**

- **Entrées** : master H + master R (ou O + G), linéaires ; aussi H, OIII, SII ensemble avec un RGB dans « Red (or RGB) » (le script en extrait R et G ; Green reste sur Select Image, sinon « wrong color space » : ce champ n'accepte qu'une image en gris) : crée HaNB, SIINB, OIIINB (icône Continuum_SHO, RGB + SHO : Starless, sur S, H, O sans étoiles et RGB_cont, copie du RGB sans étoiles)
- **Mode** : Starry
- **Output Linear Image Only** : coché
- **Noise reduction** : décochée

  * Étoiles ou disque encore visibles dans HaNB → relance en cochant Starless : soustraction plus forte (Q = 1,0 au lieu de 0,9), les images gardent leurs étoiles. Galaxie (LHaRGB) : rester en Starry (Peris, M31) ; nébuleuse (RGB + SHO) : vraies images sans étoiles et mode Starless.
  * Vue créée HaNB1 → renomme-la HaNB (H_dans_RGB et H_dans_L lisent HaNB).

**Détails, explications et sources**

Méthode

1. Choisis le master H et le RGB linéaire calibré dans « Red (or RGB) » (le script en extrait le rouge ; LHaRGB depuis le 8 octobre 2026, R master fermé dès Combinaison_RGB), ou un master R.
2. Le script calcule le coefficient et produit HaNB (gris, linéaire), sans continuum ; c'est l'icône E12 Continuum_auto du chemin principal LHaRGB.

Paramètres

- **Entrées** : Masters linéaires, alignés, gradient retiré

- **Contrôle** : Les étoiles et le disque galactique doivent disparaître de HaNB

- **Starry / Starless** : Starry (images avec étoiles), dans ce workflow où la soustraction se fait avant SXT

- **Output Linear Image Only** : Coché : sortie linéaire seule, pour injecter HaNB en linéaire (sinon le script étire et extrait le signal pur)

- **Noise reduction** : Décochée (NXT se fait à part) ; préréglé ainsi dans l'icône Continuum_auto

#### ImageBlend (Mike Cranfield)
GRATUIT

**À régler :**

- **H dans R ou L** : Lighten ou Screen, opacité 20–60 %
- **O dans G et B** : opacité 20–40 %, plus faible dans G
- **Étoiles** : Screen

**Détails, explications et sources**

Méthode

1. Choisis l'image de base et l'image à mélanger.
2. Choisis le mode et l'opacité en regardant l'aperçu, puis applique.

Paramètres

- **H dans R ou L** : Mode Lighten ou Screen, opacité 20 à 60 %

- **Étoiles** : Mode Screen

- **Étirement ou filtre par image** : Optionnel, pour équilibrer les intensités

### Narrowband
#### NarrowbandNormalization (module)
GRATUIT

**À régler :**

- **Palette** : SHO ou HOO selon ta combinaison
- **Lightness** : H (préréglé Lightness_Ha dans NBN_SHO, demande de l'utilisateur ; NBN_HOO reste à Off)
- **O3 / S2 boost** : 1 (neutre), puis monte au-dessus de 1 peu à peu ; 0 = canal supprimé (image noire si tout est à 0)
- **Shadow point** : 1 (normalisation à partir de la médiane) ; vers 0 = les zones faibles aussi, plus de bruit
- **Brightness, Highlight reduction** : 1 (neutres)
- **SCNR** : 0,7 dans NBN_SHO (demande de l'utilisateur) ; 0 dans NBN_HOO, partiel si besoin

  * Trop vert → SCNR partiel.
  * O trop discret → O3 boost.

**Détails, explications et sources**

Méthode

1. Étire les canaux avec le même fond et la même médiane (méthode), puis combine S, H et O en une image RGB selon la palette (ChannelCombination), de préférence **étirée et sans étoiles**.
2. Choisis la palette correspondante (SHO, HOO…).
3. Active l'aperçu en temps réel. Ordre de réglage conseillé (suggestion de la fiche, pas une consigne de l'auteur) : Lightness, Shadowpoint, O3 boost, S2 boost, hautes lumières, Brightness, SCNR en dernier.
4. Pour comprendre un curseur, pousse-le à fond (0 ou maximum), observe, puis reviens à une valeur raisonnable (astuce theAstroShed).
5. Utilise le SCNR intégré si un reste de vert apparaît. Garde le réglage en glissant le triangle du process sur le bureau (icône).

Paramètres

- **Palette** : Celle de ta combinaison : HOO, SHO, HSO ou HOS

- **O3 boost / S2 boost** : multiplicateurs, neutres à 1 (aide du module 1.1 : « a value greater than 1 will boost and a value less than 1 will reduce ») ; monter progressivement au-dessus de 1. Erreur corrigée le 8 octobre 2026 : les icônes étaient à 0 (modèle theAstroShed), image noire chez l'utilisateur

- **Shadow point** : point de départ de la normalisation dans les zones sombres, interpolé entre le minimum (0) et la médiane (1) de l'image (aide du module) ; vers 0 : signaux faibles normalisés aussi, plus de bruit. Ce n'est pas un point noir

- **Highlight reduction** : étirement MTF inverse sur les hautes lumières ; 1 = neutre, au-dessus de 1 réduit les hautes lumières (cœur brillant), en dessous les augmente

- **Brightness** : étirement MTF ; 1 = neutre, au-dessus de 1 éclaircit, en dessous assombrit (pas pour récupérer un écrêtage)

- **Lightness** : Off (défaut), Preserve, H, O ou S : canal qui porte la luminance, souvent H (Off : aucun ajustement ; Preserve : garde la luminosité de l'image d'entrée ; Ha : la luminosité suit le canal H, le plus net et le moins bruité, effet « plus de punch » selon un utilisateur ; Deep Space Place : Off. Formule exacte non publiée, non vérifiée. Déduit : avec Ha, les zones riches en O mais pauvres en H sont rendues plus sombres)

- **Blend mode / Ha blend** : Mode de mélange du vert, surtout pour les données de caméra couleur

- **SCNR** : 0 par défaut ; partiel, seulement si nécessaire

#### NBColourMapper (Mike Cranfield)
GRATUIT

**À régler :**

- **H** : rouge à orange
- **O** : cyan à bleu
- **S** : rouge profond ou or

**Détails, explications et sources**

Méthode

1. Ajoute chaque image narrowband sans étoiles comme une couche.
2. Assigne une teinte et une saturation à chaque couche, puis règle le mélange avec l'aperçu.

Paramètres

- **H** : Teinte rouge à orange

- **O** : Teinte cyan à bleu

- **S** : Teinte rouge profond ou or selon la palette

- **Nombre de couches** : Illimité : tu peux ajouter d'autres filtres

#### Perfect Palette Picker (SetiAstro)
GRATUIT

**À régler :**

- **Linear Input Data** : coché si tes masters sont linéaires
- **Entrées** : H, O, S sans étoiles
- **Usage** : compare les 16 vignettes, garde la meilleure

**Détails, explications et sources**

Méthode

1. _Script › SetiAstro › Perfect Palette Picker_ (version 1.3).
2. Choisis tes vues H, O et S (masters mono, de préférence sans étoiles), ou jusqu'à deux images couleur dual-band (HaO3 et S2O3).
3. Coche ou décoche _Linear Input Data_ selon l'état de tes images, puis _Create Palettes_ : 16 vignettes s'affichent.
4. Clique sur une vignette pour générer cette palette en pleine taille ; tu peux en générer plusieurs.
5. Garde la meilleure, puis équilibre-la (NarrowbandNormalization, courbes) et vérifie les couleurs SHO.

Paramètres

- **Linear Input Data** : Coché par défaut : chaque canal est étiré à une médiane de 0,25 (point noir à médiane − 2,7 σ), donc avec des niveaux comparables. Décoche si tes images sont déjà étirées

- **Palettes (16)** : 12 correspondances : HOO, HOS, HSO, HSS, OHH, OHS, OSH, OSS, SHH, SHO, SOH, SOO ; plus Realistic1, Realistic2, Foraxx et Dynamic Inverse

- **Canaux manquants** : Sans S, H le remplace (et inversement) ; Dynamic Inverse demande les trois canaux, sinon retour à SHO

- **Caméra couleur** : OSC HaO3 Dual : H = rouge, O = moyenne de G et B ; OSC S2O3 Dual : S = rouge ; l'O des deux images est moyenné

- **Usage** : Explorer les palettes avant de choisir la méthode finale ; le résultat reste à équilibrer

#### PixelMath
**À régler :**

- **Destination** : Create new image
- **Symbols** : déclare les variables
- **Formules** : prêtes dans les icônes du fichier 01

**Détails, explications et sources**

Méthode

1. Écris la formule dans RGB/K (une seule expression) ou canal par canal (décoche Use a single RGB/K expression).
2. Déclare les variables utilisées dans l'onglet Symbols.
3. Destination : Create new image pour garder l'original intact.

Paramètres

- **~x** : 1 − x

- **^** : Puissance

- **$T** : L'image cible

- **Formules prêtes** : Foraxx, réduction d'étoiles, continuum : voir les sections dédiées

### Étoiles
#### Etoiles_L (script de la fiche, galaxies, 3 décembre 2026)
Netteté des étoiles de L donnée aux étoiles RGB. Demande de l'utilisateur : « mes étoiles sur les LRGB ou HaRGB sont un peu flou », puis choix C « en plus », au chemin principal, LRGB et LHaRGB.

**À régler :**

- **Part de L** : 0,5 (0 = étoiles RGB seules ; 0,7 = plus net)
- **Saturation (LRGB)** : 0,5 (neutre ; 0,40 si les étoiles pâlissent)
- **Étirement de L_stars** : automatique (même luminosité moyenne que RGB_stars) ; sinon amount 6 (courbe de Star Stretch)

  * Anneau blanc ou coloré autour des étoiles → Part de L 0,3.
  * Cœurs blanchis → Part de L 0,3 ou Saturation 0,40.
  * Étoiles RGB seules voulues → saute l'icône, ou Ctrl+Z sur RGB_stars.

**Détails, explications et sources**

1. Cause du flou (analyse du 3 décembre 2026, image Arp 271 de l'utilisateur, réduite) : étoiles rondes partout, mais molles à côté des petites galaxies nettes. Les étoiles finales venaient du RGB seul (BXT Sharpen Stars 0,25, NXT 0,80 en linéaire, étirement MAS avec étoiles) ; L, plus nette, perdait ses étoiles (SXT_L_lineaire sans image d'étoiles) ; toute l'accentuation (BXT sur L, Sharp_MMT, HDRMT) ne touche que l'image sans étoiles.
2. SXT_L_lineaire crée L_stars (linéaire, Unscreen décoché). Etoiles_L (E##, juste avant Etoiles_screen ; aussi dans R_C_Etoiles_fond_rapide et T_Turbo_fin) : L_stars étirée par y = 3^a·x / ((3^a − 1)·x + 1), a choisi par dichotomie pour que la moyenne de L_stars étirée égale la moyenne de la luminance Rec. 709 de RGB_stars (une ligne sur h/1200) ; luminance mélangée partL × L + (1 − partL) × Y(RGB) (PixelMath exécuté sur L_stars, image cachée) ; LRGBCombination (L seule, mL 0,5, mc = saturation, sans réduction de bruit) sur une copie de RGB_stars puis recopie (cwApplyOnCopy, Ctrl+Z) ; L_stars fermée.
3. Reprend l'ancien script Etoiles_LRGB.js (2 octobre 2026, supprimé le 5 octobre) : même mélange, mais étirement calé sur RGB_stars (étirées par MAS, plus par Star Stretch). C_H_dans_L (LHaRGB) ferme HaNB_stars créée par le même SXT.
4. Sources : forum AstroBin (luminance de l'image d'étoiles donnée aux étoiles couleur avant le screen ; étoiles de L parfois gonflées) ; rubrique « Étoiles et finition » de `../sources.md`. Non vérifié : partL 0,5, étirement automatique par la moyenne, pas encore testé dans PixInsight.

#### Star Stretch (SetiAstro)
GRATUIT

**À régler :**

- **Stretch Amount** : 6 (défaut du script : 5)
- **Color Boost** : 1,3 (défaut du script : 1,0 ; criard → 1,0, pâle → 1,5)
- **Remove Green** : décoché par défaut dans le script ; COCHÉ dans l'icône Star_Stretch (voir plus bas)

  * Cœurs d'étoiles blancs (R = G = B = 1 à la sonde) → 5,5.
  * Étoiles trop grosses → 5 ou 4.
  * Étoile verte à la sonde (G au-dessus de R et de B) → coche Remove Green. Pas par défaut : après SPCC, SCNR abaisserait aussi le vert des étoiles jaunes (R 1,0 / G 0,9 / B 0,7 → G 0,85).
  * Petites seulement après réduction → Etoiles_reduites avec S 0,25, ou Etoiles_screen sans réduction ; Halo-B-Gon Extra Low.

**Détails, explications et sources**

Méthode

1. Sur l'image d'étoiles **linéaire** (narrowband) ; glisse l'icône sur l'image. Modifie l'image elle-même : garde une copie.
2. Galaxies : inutile, les étoiles viennent du RGB étiré par MAS (RGB_stars, sortie de SXT_RGB_etire).

Paramètres

- **Stretch Amount** : 6 dans l'icône (5 par défaut, 0 à 8) ; trop haut : cœurs saturés, petites étoiles envahissantes.

- **Color Boost** : 1,0 à 1,3 ; les bleues et cyan gagnent plus que les rouges.

- **Remove Green (SCNR)** : Coché dans l'icône (étoiles teintées cyan-vert).

#### NB to RGB Star Combination (SetiAstro)
GRATUIT

**À régler :**

- **Ha / OIII Stars** : images d'étoiles linéaires
- **Apply Star Stretch** : coché, Stretch Factor 5, Color Boost 1,0
- **Green Blend Ratio** : décoché (0,3 si activé)

  * Étoiles bleues verdâtres → active le ratio et monte-le.

**Détails, explications et sources**

Méthode

1. Combine les images d'étoiles H, O et S en étoiles de couleur naturelle.
2. Utile quand tu n'as pas de poses RGB pour les étoiles.

Paramètres

- **Ha / OIII Stars Image** : Images d'étoiles linéaires issues de SXT (obligatoires)

- **SII Stars Image** : Optionnelle

- **OSC Image** : Alternative pour une caméra couleur avec filtre dual-band

- **Green Channel Blend Ratio** : Décoché par défaut ; Ha to OIII ratio 0,3 si activé

- **Apply Star Stretch** : Recommandé par l'auteur ; Stretch Factor 5, Color Boost 1,0

#### StarReduction et ScreenStars (Mike Cranfield)
GRATUIT

**À régler :**

- **Méthode** : Transfer
- **S** : 0,15

  * Étoiles encore trop grosses → baisse S.

**Détails, explications et sources**

Méthode

1. StarReduction : choisis la méthode (Transfer, Halo, Star) et l'image sans étoiles de référence, règle avec l'aperçu.
2. ScreenStars : recombine l'image sans étoiles et l'image d'étoiles en mode screen.

Paramètres

- **Méthode** : Transfer pour commencer

- **S** : 0,15 ; plus bas = étoiles plus petites

- **Formules équivalentes** : Voir la section Réduction d'étoiles

#### MorphologicalTransformation
**À régler :**

- **Operator** : Morphological Selection
- **Selection** : 0,25
- **Amount** : 0,60
- **Iterations** : 1
- **Élément** : 5×5 circulaire

  * Effet trop fort → Amount 0,50.

**Détails, explications et sources**

Méthode

1. Applique sur l'image d'étoiles seule (ou avec un masque d'étoiles sur l'image complète).

Paramètres

- **Operator** : Morphological Selection

- **Selection** : 0,20 à 0,30 (sous 0,5 = érosion)

- **Amount** : 0,50 à 0,75

- **Iterations** : 1 à 2

- **Structuring element** : 3×3 à 7×7, forme circulaire, selon la taille des étoiles

#### Halo-B-Gon (SetiAstro)
GRATUIT

**À régler :**

- **Select stars-only image** : l'image d'étoiles étirée : RGB_stars (SHO : NBtoRGB_stars ; HOO : HOO_stars), avant Etoiles_screen
- **Reduction Amount** : Low (ou Extra Low)
- **Linear Data** : décoché sur une image étirée

  * Petites étoiles réduites ou effacées aussi → normal (son masque ne protège que les cœurs) : utilise Etoiles_grosses.
  * Pas assez → relance en Low plutôt que Med ou High (Med = 4 courbes, High = 9).
  * Déjà recombiné → Ctrl+Z sur l'image, Halo-B-Gon sur l'image d'étoiles, puis relance Etoiles_screen.

**Détails, explications et sources**

Méthode

1. Sur l'image d'étoiles seule (avant Etoiles_screen) ; modifie l'image elle-même. Un masque protège les cœurs, une courbe assombrit les halos.

Paramètres

- **Reduction Amount** : Low par défaut (1 passe) ; Med = 4 courbes, High = 9 : essaie Extra Low ou Low d'abord.

- **Linear Data** : Coché seulement sur une image d'étoiles encore linéaire.

- **Icône** : Le script ne lit aucun paramètre : réglages dans le dialogue.

#### CorrectMagentaStars
**À régler :**

- **Amount** : 0,8

  * Magenta encore visible → monte vers 1.

**Détails, explications et sources**

Méthode

1. Menu Script › Utilities › CorrectMagentaStars.
2. Applique sur l'image SHO finale, étoiles comprises. Le script inverse l'image, retire le vert avec SCNR (le magenta devient vert une fois inversé), puis la réinverse.

Paramètres

- **Amount** : 0,8 (défaut) ; plage 0 à 1. C'est la force du SCNR appliqué à l'image inversée

### Finition
#### CurvesTransformation
**À régler :**

- **RGB/K** : courbe en S : 0,25 → 0,19 et 0,75 → 0,81
- **S (saturation)** : milieu 0,5 → 0,58 en galaxies (LRGB, LHaRGB ; 0,65 trop saturé, gardé en option Finition_saturee), 0,65 en narrowband
- **Masque** : Masque_L

  * Trop saturé → S à 0,60 ; ternes → 0,72. Pas assez → option Boost_finition.
  * Fond qui sature ou se colore → vérifie le masque.
  * Teinte à corriger (SHO) → canal H, petits déplacements.

**Détails, explications et sources**

Méthode

1. Sur l'image sans étoiles étirée, sous Masque_L. Ordre : contraste (RGB/K), saturation (S), teinte (H) si besoin, par petits déplacements.

Canaux

- **RGB/K** : Courbe en S 0,25 → 0,19, 0,75 → 0,81.

- **S** : Saturation selon la saturation : sature les pixels ternes sans toucher aux autres ; milieu 0,5 → 0,58 en galaxies (0,65 : option Finition_saturee), 0,65 en narrowband.

- **H** : Teinte : en SHO, déplace le vert vers l'or ou règle le cyan.

- **c** : Chroma (utilisé par Boost_final).

#### LocalHistogramEqualization
**À régler :**

- **Icône LHE (passe 1)** : Kernel Radius 150, Amount 0,30
- **Icône LHE_fin (passe 2)** : Kernel Radius 40, Amount 0,25
- **Contrast Limit** : 2,0
- **Histogram Resolution** : 12-bit pour LHE (rayon 150), 10-bit pour LHE_fin (rayon 40)
- **Circular Kernel** : coché
- **Masque** : Masque_L

  * Effet artificiel ou halo sombre autour de la galaxie → 0,20 puis 0,16.
  * Bruit qui ressort → Contrast Limit 1,5.
  * Anneaux autour des objets brillants → Kernel Radius plus grand.
  * Pousser un peu → option Boost_finition_light (courbe très légère, saturation 0,57, LHE rayon 80 à 0,12). Pousser plus → Boost_finition (saturation 0,60, LHE 0,20), qui peut donner des bras cyan et un aspect peint à 1:1.
  * Anneaux ou paliers autour d'un cœur brillant (postérisation) → Histogram Resolution plus haute (déjà 12-bit dans l'icône LHE) ; s'ils restent, essaie sans HDRMT_50.

**Détails, explications et sources**

Méthode

1. Sur l'image sans étoiles étirée, sous masque de luminance (Masque_L) : sans masque, le fond bruité prend du contraste.
2. Deux passes : grand rayon puis petit rayon, Amount faible (LHE s'exagère facilement). Icônes : 150 px puis 40 px.
3. LHE réduit un peu la saturation : reprends-la aux courbes si besoin.

Paramètres

- **Kernel Radius** : taille des structures renforcées ; doc officielle : 32 à 128 conviennent [résumé] ; Ron Brecher monte à 150 (M51 2026, NGC 2903), comme l'icône LHE ; plus grand à fort échantillonnage.

- **Contrast Limit** : 1,5 à 2,0 ; reste sous 3.

- **Amount** : 0,15 à 0,35 par passe.

- **Histogram Resolution** : 12-bit pour 150 px, 10-bit pour 40 px (anneaux ou paliers : plus haut).

- **Circular Kernel** : Coché.

#### HDRMultiscaleTransform
**À régler :**

- **Number of layers** : 6
- **Iterations** : 1
- **To lightness, Preserve hue, Lightness mask** : cochés
- **Tout le reste** : valeurs de l'icône

  * Pas assez → 2 itérations.
  * Icône des workflows : `Opt_HDRMT_50`, conteneur qui applique HDRMT à 50 % (copie `HDR_avant`, HDRMT, puis 0,5 × résultat + 0,5 × copie ; la copie est fermée automatiquement à la fin).
  * Plus ou moins d'effet → change a (0,5) dans la formule HDR_melange : 0,7 plus fort, 0,3 plus doux. Luminosité et détail du cœur varient en sens inverse : a plus haut = plus de détail, mais cœur plus sombre et plus terne (HDRMT comprime les hautes lumières et ne travaille que la luminosité).
  * Cœur détaillé ET lumineux → `Opt_HDRMT_eclat` : HDRMT à 40 % puis Boost_finition_light (courbe très légère, saturation, LHE doux sous masque) en un glisser ; essayé sur NGC 1532 (cœur laiteux à 0,5, terne à 1).
  * Grandes structures (CDK17) → essaie 7 couches.

**Détails, explications et sources**

Méthode

1. Sur l'image sans étoiles étirée, pour le détail des zones brillantes ; _Lightness mask_ remplace un masque externe.
2. Dans les icônes, mélangé à 30, 40 ou 50 % avec l'original (HDRMT_30/40/50).

Paramètres

- **Number of layers** : 6 (échelles jusqu'à 32 px) ; 7 à essayer en bin 1 au CDK17.

- **Number of iterations** : 1.

- **To lightness, Preserve hue, Lightness mask** : Cochés.

- **Median transform, Deringing** : Décochés ; à essayer contre des anneaux sombres.

#### SCNR
**À régler :**

- **Color to remove** : Green
- **Protection** : Average Neutral
- **Amount** : LRGB 1,0 ; SHO 0,50–0,80

  * HOO → souvent inutile.

**Détails, explications et sources**

Méthode

1. Retire un excès de vert. Rarement utile en LRGB après SPCC, souvent utile en SHO. Galaxies (LRGB, LHaRGB) : option Opt_SCNR_RGB (P4, demande de l'utilisateur, 18 octobre 2026) sur le RGB SANS étoiles, après SXT_RGB_etire, avant GHS_3_fond et LRGB ; les étoiles ont leur propre SCNR (SCNR_etoiles_vert sur RGB_stars).

Paramètres

- **Color to remove** : Green

- **Protection method** : Average Neutral

- **Amount** : 1,0 (défaut) convient dans la plupart des cas ; 0,50 à 0,80 pour garder un peu de vert en SHO

#### CloneStamp
Option Opt_CloneStamp (P4, LRGB et LHaRGB, demande de l'utilisateur, 18 octobre 2026) : instance vide, double-clic pour ouvrir la fenêtre. Sur l'image étirée SANS étoiles (L après les GHS, RGB après SXT_RGB_etire), avant LRGB : restes d'étoiles, traces de satellite, poussières, pixels chauds.
- Ctrl+clic sur une zone propre = source ; clic ou glisser sur le défaut = clonage ; Ctrl+Z / Ctrl+Y dans la fenêtre = annuler / refaire ; Execute (coche verte) = valider (code PCL CloneStampInterface.cpp).
- Radius, Softness, Opacity : bord visible -> Softness plus haut ; motif répété -> changer souvent de source.
- Instance : version 256, tables cloner et actions vides, width 0, height 0, couleurs 0xffe0e0e0 (défaut du module). Chargement dans PixInsight non vérifié.

## Versions au 20 octobre 2026 (revue maj-kb, sources dans ../sources.md)

- PixInsight : 1.9.5, build 1706 (28 septembre 2026) ; rien de plus récent. Build 1705 : PSF type Auto essaie plusieurs modèles (Moffat, Gaussienne) : SPFC et SPCC peuvent donner des résultats un peu différents d'avant. MLDenoise disponible aussi sous Windows (pas utilisé par les icônes).
- RC Astro : suite unifiée 2.6.10 (10 octobre 2026), dépôt unique https://www.rc-astro.com/PixInsight (retirer les anciens dépôts RC Astro), menu Process › RCAstro. Paramètre `ml_version` (0 = dernier modèle) à la place de `ai_file`. BXT ML5 (28 août 2026), payant si la licence a plus d'un an ; NXT AI3, SXT AI11 inchangés. Avertissements possibles à l'ouverture d'anciennes icônes (paramètres supprimés), sans danger.
- Icônes : toutes les instances RC Astro en `ml_version = 0` (dernier modèle installé) depuis le 20 octobre 2026 (demande de l'utilisateur : « met la derniere version toujours » ; avant, les 13 BXT Correct Only du modèle `BlurX_CorrectOnly` de `build/templates.json` étaient en 4). BXT ML5 : gratuit si la licence a moins de 365 jours, sinon 49,95 $ ; une licence ML4 reste valable (avec 0, le module prend le dernier modèle installé).
- MAS 1.1, GHS 3.1.0, NarrowbandNormalization 1.1, MARS DR2 : inchangés. Scripts SetiAstro : dépôt https://updates.setiastro.com/, mêmes versions et MD5 que les icônes.
- Toolbox du 18 octobre 2026 : CombineHaToRGB.js v1.10 recompilé (moteur V8, mêmes paramètres) ; MD5 de l'icône E15 LHaRGB mis à jour (7061c2ce12eb08a05413140f29466c21, calculé sur le paquet du 18 octobre ; demande de l'utilisateur, 20 octobre 2026). Toolbox à mettre à jour dans PixInsight, sinon effacer le MD5 de l'icône.

## Veille du 20 octobre 2026 (rapport : ../veille/veille-2026-10-20.md)

- PixInsight 1.9.4 (mai 2026) : moteur JavaScript V8 (cause des `#engine v8`), instances Script distinctes des process, identifiants d'images automatiques (Préférences › Global Object Identifiers : à laisser désactivé, Renommer_auto nomme les vues), icônes ABE / SubframeSelector anciennes à refaire (aucune dans nos xpsm).
- PixInsight 1.9.5 : ImageSolver option « recursive surface splines » (astrométrie plus précise) ; XISF enregistrés en 1.9.5 illisibles avant 1.9.5 ; aperçus 32 bits pour MAS, MMT, MLT.
- Scripts à connaître : SyntheticLuminance 1.1 (Cosmic Photons, super-L pondérée au meilleur rapport signal/bruit), ColourMask 2.2, ChannelDesigner (palettes avec aperçu), Astro Contrast Enhancer (Cosgrove, bêta, dépôt non signé), SkySolver (bêta, résolution en aveugle).
- Hors PixInsight : rien ne bat BXT, NXT, SXT et MGC pour ce matériel (Siril 1.4, SASpro, SyQon, GraXpert, StarTools, APP 2.0) ; Camera Raw : ne pas utiliser Denoise ni l'IA générative sur une image astro.
- À suivre : Gaia DR4 (2 décembre 2026, base SPCC / ImageSolver probable), outils IA natifs annoncés par PixInsight.

## PixInsight 1.9.6 (veille du 4 novembre 2026, rapport : ../veille/veille-2026-11-04.md)

- 1.9.6 « Lockhart », build 1713 (Windows, macOS, Linux), installeur complet ; Windows testé seulement sous Windows 11 ; AVX2 / FMA3 exigés.
- ImageSolver 6.6.0 : résolution en aveugle (paramètre « Blind solver » : Automatic par défaut, Always, Disabled ; script BlindSolver) avec index Gaia DR3 locaux, téléchargés à part et choisis dans les préférences du process Gaia (`g17` 1,8 Go, champs 0,25° à 80° : suffit pour le CDK17 + QHY600 ; `g19` 11 Go, jusqu'à 0,07°).
- Risque pour les icônes : GC_Solver_auto et ImageSolver_Date incluent `../ImageSolver/ImageSolver.js` ; version 6.6.0 non lue (GitLab encore en 6.4.2 le 4 novembre 2026) : à tester (non vérifié).
- Crop, DynamicCrop, Rotation, Resample… transforment la solution astrométrique linéaire au lieu de l'effacer.
- MGC : facteurs d'échelle automatiques, Edge correction (désactivé par défaut), pixels à zéro = sans données, « Allow MARS mosaics » (désactivé) ; les icônes gardent scaleFactor 1,00.
- Nouveaux : MultiscaleTGVDenoise (TGVDenoise obsolète), ImageAnalysis (SubframeSelector obsolète), AstrometricRegistration, FeatureRegistration, WBPP / FBPP 3.2.0, ImageIntegration 1.8.0 ; MLDenoise sur plus de GPU NVIDIA ; graphes natifs SPCC / SPFC ; aperçus 32 bits HT, Curves ; XISF révision 2 ; modules PNG, WebP, JPEG XL, BigTIFF, XMP / EXIF en TIFF ; fenêtres « Contained » et police Inter par défaut ; Pyth4PI bloqué.
- Dépôts au 21 novembre 2026 (fichiers updates.xri lus) : RC Astro 2.6.11 du 6 novembre 2026 (1.9.5:1.9.99 ; exécution plus rapide de tous les outils d'après l'historique des versions RC Astro) ; GHS module 3.2.0 du 4 novembre 2026 (aperçu en temps réel 32 bits, rien à changer aux icônes) ; NarrowbandNormalization 1.0 (inchangé) ; SetiAstro paquet du 31 octobre (inchangé) ; Toolbox du 29 novembre 2025 (inchangé) ; GraXpert : process retiré (voir la section GraXpert). Gaia DR4 annoncé par l'ESA pour le 2 décembre 2026 (index astrométriques PixInsight correspondants : rien trouvé). MARS : toujours DR2 (juin 2026).
- Dépôts au 4 novembre 2026 : RC Astro 2.6.10 (1.9.5:1.9.99), SetiAstro (1.9.4:1.9.9 ; BlindSolver2000 et Cosmic Clarity retirés le 31 octobre), Toolbox (1.9.4:1.9.7), GHS, NarrowbandNormalization, Cosmic Photons (jusqu'à 1.9.99) : installables en 1.9.6. GraXpert : dépôt injoignable ce jour.

## Veille du 21 novembre 2026 (rapport : ../veille/veille-2026-11-21.md)

- **Module GraXpert pour PixInsight retiré** (DeepSkyForge, ~16 novembre 2026, règle CPD 5.5 : pas de composants d'autres applications astro). Dépôt en redirection : à retirer de Manage Repositories (son échec peut bloquer les autres mises à jour). Le module installé marche encore, mais ne reviendra pas après une réinstallation de PixInsight : les icônes GraXpert (narrowband au chemin principal, options LRGB / LHaRGB) en dépendent.
- Règles CPD 1.0.2 (en vigueur le 12 décembre 2026) : visent le code signé ; scripts personnels non signés non concernés.
- PixInsight 1.9.6 build 1718 (13-14 novembre) : recherche d'objets hors ligne, ExtendedSources, ImageSolver / BlindSolver grands champs, GradientCorrection 1.3.0 utilisable par script, SPFC / MGC en lot corrigés, Pause/Abort corrigé après un process lancé par script. Build 1719 (~20 novembre) : accélération GPU optionnelle (NVIDIA compute 5.2+, pilote Windows 527.41+), LHE corrigé (bords droit et bas), HDRMT en une transformée.
- RC Astro suite 2.6.11 (6 novembre) ; anciens dépôts par outil fermés le 11 décembre 2026 (garder https://www.rc-astro.com/PixInsight). GHS module 3.2.0 (4 novembre, aperçus 32 bits, mêmes paramètres).
- CDS (VizieR, SIMBAD) toujours dégradé au 18 novembre ; Gaia DR4 le 2 décembre 2026, pas d'index PixInsight annoncé.

## BXT ML5 : réglages (20 octobre 2026)

- L'utilisateur a la licence ML5 ; toutes les icônes en `ml_version = 0` prennent ML5.
- RC Astro : plus net que ML4 à réglage égal, aucun réglage conseillé, manuel pas mis à jour. Forums : étoiles plus petites ; fausses étoiles ou beignets dans les coins aberrants même en Correct Only (correctif annoncé ; contournement : Correct Only en ML4).
- Réglages actuels des icônes : Sharpen Stars 0,25, Halos 0 partout ; Nonstellar 0,50 (RGB galaxies), 0,50 (L galaxies et H du LHaRGB, 0,80 avant le 20 octobre 2026), 0,60 (narrowband) ; PSF auto.
- L passé à 0,50 après le benchmark (accord de l'utilisateur) ; contrôler les coins après Correct Only.

## Revue du 20 octobre 2026, deuxième passage (gradient, couleur, étirement, finition)

- MAS : article officiel de Vicent Peris (30 décembre 2025) : Target background 0,10-0,20 en général, 0,25-0,40 pour les grands objets étendus (soutient MAS_canaux 0,25) ; Dynamic range compression 0,4 dans l'exemple (= icône) ; Contrast recovery « dans la plupart des cas » ; pas de saturation sur les objets à très grande dynamique (MAS sans saturation, puis HDRMT, puis courbes). Kaessler (janvier 2026) : galaxies fond 0,12-0,14, DRC 0,8-1,0 (diverge de l'éditeur) ; fond jamais sous 0,12.
- Statistical Stretch v2.3 : options absentes de la fiche : No Black Clip, Luma Mode, Luma Blend 0,60, Calculate Clipped Pixels, itérations (sans effet sur l'icône, réglages par défaut).
- MGC : Stirling Astrophoto (août 2025) confirme ImageSolver -> SPFC -> MGC -> SPCC et les réglages des icônes ; erreurs « ratio between target and reference fields exceeds the acceptable range » avec MARS DR2 sur L (forums) : changer Gradient scale ou la séparation. Ranger la base MARS hors du dossier PixInsight (une réinstallation l'efface). Galaxies brillantes dans le modèle : monter Scale factor. Couverture MARS à 2 939 mm non vérifiée.
- Build 1705 : corrige aussi la lecture des bases Gaia locales XPSD (étoiles faibles manquantes) : retester ImageSolver en local avant de conclure à une base incomplète. Gaia DR3/SP : petit jeu (11 Go) pour les champs larges à moyens, jeu complet (63 Go) probablement préférable au CDK17 (champ d'environ 0,7° × 0,47°).
- SII Antlia 3 nm : 671,6 nm chez Agena et Rother Valley, 672,4 nm (icônes) chez Deep Space Astronomy ; écart faible pour 3 nm de bande.
- LinearFit : Reject high 0,92 confirmé seulement pour Siril ; référence H d'après theAstroShed ; AutoLinearFit conseille « Lowest mean » (non vérifié).
- Finition : Brecher, M51 (7 juin 2026) : LHE 150 / 0,25 puis 40 / 0,35, Contrast limit 1,5 (icônes : 150 / 0,30 puis 40 / 0,25, limite 2,0) ; NGC 2903 (2023) : LHE 40 / 100 / 150, MMT couches 1 à 5 biais 0,03-0,05 (proche de Sharp_MMT +0,04). Contrast limit : 1,5 (Brecher), 1,7 (tutoriel officiel NGC 7023), 2,0 (icônes) : tous dans la plage 1,5-3.
- Formules Blanshan : identiques au code d'AutoIntegrate, désormais dans `AutoIntegrateEnhancementsEngine.js` ; S = 0,15 par défaut, 0,20 dans l'icône Etoiles_reduites (choix).

## Export_TIFF : ouvrir dans Photoshop (22 octobre 2026)

Demande de l'utilisateur : « il est possible d'avoir un script qui ouvre le fichier en tif 16bits dans photoshop directe dans piwinsight? ». Option `photoshop` d'Export_TIFF.js (case « Ouvrir ensuite dans Photoshop » dans la fenêtre), fausse par défaut : après l'enregistrement du .tif, PC : Photoshop.exe lancé directement en processus indépendant (`ExternalProcess.startProgram`, depuis le 7 novembre 2026 ; avant : `cmd /c start` + `waitForFinished`, qui gelait parfois PixInsight) (Photoshop.exe le plus récent de C:/Program Files/Adobe/Adobe Photoshop*, ou chemin `photoshopExe`) ; Mac : `open -b com.adobe.Photoshop`. Photoshop introuvable = avertissement, l'export reste fait. Icônes des workflows non changées (LRGB et LHaRGB compris) : pour l'avoir à chaque export, mettre `photoshop = true` dans l'icône. API ExternalProcess (start, waitForFinished) et FileFind : non vérifiées dans la documentation PJSR, non testé dans PixInsight.

## Lecture_Photoshop : rouvrir le .tif retouché (22 octobre 2026)

Demande de l'utilisateur : « et ensuite les modifs de photoshop pourraient etre reouverte dans pixinsight via une icone? ». Export_TIFF retient le chemin du .tif écrit (clodoweg_objet.jsh, clé `clodoweg/lastExport`). Lecture_Photoshop.js ouvre ce fichier (ImageWindow.open) dans une nouvelle vue `<nom>_PS` ; paramètre `fichier` pour forcer un autre chemin. Dans Photoshop : enregistrer par Ctrl+S, même fichier, en TIFF. Icônes Opt_Export_Photoshop (Export_TIFF, photoshop = true) et Opt_Lecture_Photoshop en options P7 des 5 workflows, après Export_TIFF, avant Fermer_tout (demande de l'utilisateur : « ne touche pas a l'Export_TIFF par defaut qui est utilisé dans les rapide. Crée un Export Photoshop et un Lecture photoshop que tu met en option »). Non testé dans PixInsight.

Gel de PixInsight à l'ouverture dans Photoshop (7 novembre 2026, retour de l'utilisateur) : `waitForFinished` appelé depuis le fil principal peut geler toute l'interface (doc PCL d'ExternalProcess). Photoshop est maintenant lancé par `ExternalProcess.startProgram` (processus indépendant, sans attente ; repli : `start` sans attente, objet gardé en global). Nom PJSR `startProgram` déduit de la méthode PCL StartProgram : non vérifié, non testé dans PixInsight.

## Opt_Export_Photoshop et Opt_Lecture_Photoshop sur tmp.tiff (8 novembre 2026)

Demande de l'utilisateur : « je veux opt Opt lecture photoshop et opt export photoshop ne travaille plus sur le nom de l'objet mais sur un tmp.tiff ». Paramètre `temp` (Export_TIFF.js et Lecture_Photoshop.js, case dans les fenêtres), vrai dans les deux icônes : fichier `tmp.tiff` du dossier temporaire (cwTempTiff dans clodoweg_objet.jsh : File.systemTempDirectory, sinon %TEMP%, sinon dossier personnel), remplacé à chaque export ; hors du dossier de l'objet, donc ignoré par copie_tiff_pc.bat. Export_TIFF du chemin principal inchangé (nom de l'objet, .tif). Vue relue : tmp_PS. Non testé.

## ImageSolver : magnitude 17 en LHaRGB (20 novembre 2026)

Retour de l'utilisateur (turbo LHaRGB en échec) : journal ImageSolver « Catalog Gaia DR3/SP (XPSD): 164 objects », puis 16 étoiles de référence dans le champ (26 au second essai) contre 579 détectées dans l'image, « 0 star pair matches found - need at least 8 matched stars », « Unable to find an initial linear transformation ». Diagnostic : à magnitude 15, un champ de galaxie (loin de la Voie lactée) de 42′ × 28′ ne contient qu'une vingtaine d'étoiles Gaia DR3/SP : trop peu pour l'appariement. Fait : `solver_magnitude = 17` dans toutes les icônes ImageSolver de LHaRGB (ImageSolver, Solver_auto, conteneurs, turbo) ; Gaia DR3/SP (sources avec spectres XP) s'arrête vers G ≈ 17,6 (de mémoire, non revérifié). Si l'échec persiste : vérifier les coordonnées de départ (mots-clés RA / DEC de l'image) et la résolution (0,264″/px, focale 2939 mm, pixel 3,76 µm). LRGB : même réglage (magnitude 17), accord de l'utilisateur (« oui », 20 novembre 2026).
Suite (20 novembre 2026, journal suivant de l'utilisateur) : à magnitude 17, 54 à 78 étoiles de référence et 16 à 43 paires « putatives », mais « RANSAC: Unable to find a valid set of star pair matches » à tous les essais : la géométrie ne colle pas (échelle, centre ou orientation). Résolution imposée par l'icône : 0,262″/px (focale 2939 mm, pixel 3,76 µm, bin 1). Hypothèse : images du RGB en bin 2 (0,52″/px) ou en drizzle 2× (0,13″/px). Fait : GC_Solver_auto.js et ImageSolver_Date.js ajustent le pixel effectif d'après le plus grand côté de l'image (9576 / côté ≥ 1,5 : × arrondi ; ≤ 0,67 : ÷ arrondi), message dans la console. API : `engine.metadata.xpixsz`, `focal`, `useFocal`, `resolution`, `ResolutionFromFocal()` (PJSR, src/scripts/AdP/WCSmetadata.jsh, relu le 20 novembre 2026). Si l'échelle est bonne : vérifier le centre (RA / DEC de l'en-tête, ici 14 h 03 m 24 s, −6° 04′).
Résolution réussie à la main (20 novembre 2026, capture de la fenêtre ImageSolver 6.6.0 de l'utilisateur : « ca marche quand je faiis ca a la main ») : Blind solver Automatic, focale 2957,413 mm, pixel 3,76 µm (0,262″/px), catalogue EN LIGNE PPMXL, magnitude 15, Topocentric, Distortion Correction. Fait : LRGB et LHaRGB réglés comme ça (solver_catalogMode 1, solver_catalog PPMXL, solver_magnitude 15, metadata_focal 2957.413 ; serveur VizieR de l'icône inchangé : IDIA). « Blind solver » (nouveau dans ImageSolver 6.6.0 / PixInsight 1.9.6) : identifiant du paramètre inconnu, non repris. Pourquoi le local Gaia DR3/SP échoue sur ces champs : non établi.
Recherche aveugle (20 novembre 2026, capture du script BlindSolver 1.0.0 de PixInsight 1.9.6, index « C:/GAIA/gdr3-idx-1.0.0-g17.xpsd » ; « sinon utilise ce process la ») : ImageSolver 6.6 contient le même solveur aveugle (ImageSolverEngine.js, PJSR, relu le 20 novembre 2026) : réglage `blindSolver` (BlindSolverMode : Automatic 0, Always 1, Disabled 2) ; l'index vient du process Gaia (`get-info`, `astrometricIndexFilePath`) ; en mode Automatic, la recherche aveugle ne part qu'après un échec ET si l'index est trouvé (le journal de l'utilisateur n'en montrait aucune). Fait : `solver_blindSolver = 1` (Always) dans toutes les icônes ImageSolver de LRGB et LHaRGB (Solver_auto du turbo compris), puis le même jour dans SHO sans RGB, RGB + SHO et HOO (seulement cette ligne : catalogue, magnitude et focale du narrowband inchangés) : centre et échelle trouvés d'après les étoiles, sans se fier à l'en-tête ; puis affinage avec le catalogue (PPMXL en ligne). Non testé.
