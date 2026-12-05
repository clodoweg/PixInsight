# Techniques : GHS, réduction d'étoiles, masques, règles d'or

Méthode GHS en détail (SP, LP, HP, valeurs de départ et de contrôle), formules de réduction d'étoiles de Bill Blanshan, masques, règles générales.

Issu de l'ancienne fiche HTML `docs/pixinsight-workflow.html` (octobre 2026) ; sources dans `docs/sources.md`.

## Méthode GHS en détail
GHS étire en plusieurs passes : tu choisis où placer le contraste (SP), sa concentration (b) et ce que tu protèges (LP, HP). D'après la documentation officielle de GHS.

Courbes GHS (SP = 0,1) : la pente est maximale en SP ; avec b = 10, l'étirement reste concentré autour de SP.

### Les paramètres
Paramètre| Plage| Rôle  
---|---|---  
Stretch factor (ln(D+1))| 0 à 20| Force de l'étirement. 0 ne change rien.  
Local intensity (b)| −5 à 15| Concentration de l'étirement autour de SP. Élevé : l'histogramme s'élargit fortement autour de SP. Bas ou négatif : l'image s'éclaircit globalement sans élargir l'histogramme.  
Symmetry point (SP)| 0 à 1| Niveau où le contraste ajouté est maximal.  
Protect shadows (LP)| 0 à SP| En dessous de LP, étirement linéaire : garde le contraste des ombres et empêche le fond de devenir trop sombre.  
Protect highlights (HP)| SP à 1| Au-dessus de HP, étirement linéaire : garde le contraste des hautes lumières (cœur de galaxie, nébuleuse brillante).  
Colour mode| —| RGB/K : canal par canal, peut délaver les couleurs. Colour : moyenne pondérée des canaux, garde la saturation. Lightness : canal L* seul. Saturation : saturation seule. Red, Green, Blue : un seul canal.  
  
### Affiner SP, LP et HP
Contraste maximal en SP ; sous LP et au-dessus de HP, étirement linéaire (zones protégées).

Toujours LP ≤ SP ≤ HP ; au départ LP = 0 et HP = 1.

**Ordre :** place SP, puis règle b et Stretch factor, puis HP, puis LP. Lis chaque niveau dans l'image avec la sonde 15×15, aperçu en temps réel activé.

Curseur| Comment le régler| Bon réglage  
---|---|---  
**SP**  
où va le contraste| Clique sur la zone à faire ressortir, puis _Send to SP_ (1er étirement : signal faible juste au-dessus du fond ; ensuite : une zone plate).| L'histogramme s'élargit le plus possible. S'il glisse vers la droite sans s'élargir (fond qui s'éclaircit, bruit qui ressort) : SP trop bas. S'il reste à gauche et s'élargit peu : SP trop haut.  
**HP**  
protège les zones brillantes| Pars de 1 ; baisse vers la valeur lue sur la zone la plus brillante (cœur, étoiles).| Le cœur garde son détail dans l'aperçu, l'histogramme ne s'accumule plus à droite (vue logarithmique). Si toute l'image s'assombrit, HP est trop bas : remonte-le.  
**LP**  
protège le fond| Pars de 0 ; si le fond devient trop sombre, monte vers sa valeur, sans dépasser SP.| Le fond garde du détail et ne se colle pas à 0.  
  
**Exemple, 2e passe sur une nébuleuse :** fond lu à 0,25, nébulosité plate à 0,40, cœur brillant à 0,85. Mets SP = 0,40, b = 4, puis monte Stretch factor vers 1,5. Le cœur sature : HP = 0,8. Le fond descend à 0,16 : LP = 0,15. Applique.

### Valeurs de départ par étape
Calculées avec les équations de GHS ; affine à l'aperçu.

Étape| Stretch factor| b| SP| HP| LP| Résultat visé  
---|---|---|---|---|---|---  
**1\. Premier étirement**  
GHS_1_premier| selon le fond lu :  
0,0005 → 7  
0,001 → 6,5  
0,002 → 5,5  
0,005 → 4,5  
0,01 → 3,5  
0,02 → 2,5| 10| valeur du fond (pic) ou du signal le plus faible| 1| 0| pic de l'histogramme à **0,25**  
**2\. Contraste**  
GHS_2_contraste| 1 à 2 (icône : 1)  
(0,5 léger, 3 trop fort)| 4  
(3–5)| zone plate au-dessus du fond, souvent 0,30–0,45 (icône : 0,35) ; jamais sur le fond (0,25)| 0,9  
(0,8–0,85 si le cœur sature)| 0  
(0,10–0,15 si le fond passe sous 0,20)| zone SP plus contrastée, fond vers 0,20–0,25 (icône : 0,25 → 0,23)  
**3\. Fond**  
GHS_3_fond| 0,8 à 1,2 (icône : 1)  
(≈ 1 pour un fond à 0,22–0,25)| 10| fond lu − 0,03 (icône : 0,20 pour un fond à 0,23)| = SP| 0| fond final 0,12–0,14  
  
Narrowband : O et S demandent un Stretch factor plus élevé pour le même fond que H. GHS_1_premier est à 0 dans l'icône (sans effet tant qu'il n'est pas réglé). Après Statistical Stretch : GHS_3_fond avec SP = HP = 0,22.

### Préparation
  * Image linéaire, sans gradient, calibrée (SPCC), passée dans BXT. Galaxies : avec ses étoiles (HP sous leur cœur) ; narrowband : sans étoiles.
  * Sonde de lecture (readout) en 15×15, moyenne. Retire l'autoSTF avant d'activer l'aperçu en temps réel.

1. #### Premier étirement

     * Transformation type : **Generalized Hyperbolic**.
     * Clique dans l'image sur la **zone intéressante la plus faible** (nébulosité ténue, bras de galaxie), puis sur _Send to SP_.
     * **Local intensity (b) ≈ 10** : étirement très concentré sur ce niveau.
     * Monte **Stretch factor** jusqu'à un pic de l'histogramme à **0,25** (valeurs de départ).
     * Aperçu en temps réel, affine SP (_highest sensitivity_), puis applique.
2. #### Garder les couleurs (image couleur)

     * Colour mode **Colour** plutôt que RGB/K ; zones saturées : clip mode **RGBBlend**.
3. #### Ajouter du contraste

Deuxième passe et suivantes, sur l'image déjà étirée :

     * Clique sur une zone plate (halo de galaxie), _Send to SP_ : en général 0,30 à 0,45, jamais sur le fond.
     * **b entre 3 et 5** , Stretch factor **1 à 2**.
     * **HP** 0,9 ; 0,8–0,85 si un cœur ou des étoiles saturent. Fond sous 0,20 : **LP** 0,10–0,15.
4. #### Assombrir le fond sans écrêter

Plus propre qu'un point noir en Linear, qui détruit des données.

     * Transformation type : **Generalized Hyperbolic** (pas Linear).
     * **SP = HP** = fond lu − 0,03, **LP = 0** , **b ≈ 10**.
     * Stretch factor **0,8 à 1,2** jusqu'à un fond vers 0,12–0,14.
5. #### Les étoiles

     * **Galaxies (LRGB, LHaRGB)** : GHS sur L SANS étoiles (SXT_L_lineaire en linéaire) ; RGB étiré par MAS avec ses étoiles, puis SXT_RGB_etire (RGB_stars, remises à la fin).
     * **Narrowband** : GHS sur l'image sans étoiles ; les étoiles s'étirent à part avec Star Stretch.
6. #### LRGB : accorder L et RGB

     * Même fond et médiane proche sur L et RGB : lis-les à la sonde au même endroit.

**Contrôle à chaque passe :** garde un œil sur l'histogramme. Aucun pic collé à 0 (fond écrêté) et aucune accumulation à 1 (cœurs brûlés).

### Valeurs de référence : ni trop, ni pas assez étiré
Échelle 0–1 de PixInsight (équivalent sur 255 entre parenthèses).

Fond vers 0,20–0,25 après le 1er étirement, 0,12–0,14 dans l'image finale, jamais 0.

Moment| Valeur à viser  
---|---  
Fond de l'image finale| Gris foncé, **0,12–0,14** (30–35 sur 255)  
Couleur du fond| **R = G = B** , à quelques unités près (on ne lit jamais exactement la même valeur partout)  
Point noir| **Jamais 0** : aucun pixel du fond écrêté  
Selon le bruit| Données bruitées : haut de la fourchette (0,14–0,15). Données propres, après NXT : 0,10–0,12  
Hautes lumières| Seuls les cœurs des étoiles les plus brillantes atteignent 1 ; le cœur d'une galaxie ou d'une nébuleuse garde du détail  
  
### Comment contrôler dans PixInsight
1. **Valeur du fond :** preview sur du fond vide, puis _Process › Image › Statistics_ : lis la **médiane** de chaque canal.
2. **Écrêtage :** dans HistogramTransformation, le nombre de pixels écrêtés en bas doit rester à 0 (ou presque), sans pic collé au bord gauche.
3. **Hautes lumières :** si la lecture donne 1,0 sur de grandes zones, baisse HP (GHS) ou utilise Highlight reduction.

Trop étiré| Pas assez étiré  
---|---  
Fond grisâtre ou granuleux, bruit visible| Image sombre, extensions faibles invisibles (bras de galaxie, nébulosité diffuse)  
Halos, étoiles grosses et blanches| Aspect très contrasté, « découpé » sur du noir  
Couleurs délavées| Fond sous 0,08, ou pixels à 0  
Fond au-dessus de 0,18–0,20 dans l'image finale| Histogramme collé à gauche  
  
**Test simple :** regarde l'image en plein écran à 100 %, puis en vignette, et sur un autre écran (téléphone) : un écran trop lumineux pousse à trop assombrir le fond.

## Comparer les étirements (GHS, MAS, Statistical Stretch, EZ Soft Stretch)

Question de l'utilisateur (5 octobre 2026). Sources : `sources.md`, rubriques « Critique LRGB et LHaRGB » et « Étirements comparés ».

| Outil | Principe | Étoiles (étirées avec) | Contrôle | Pour qui dans le process |
|---|---|---|---|---|
| GHS (GeneralizedHyperbolicStretch) | courbe hyperbolique réglée à la main : SP (où va le contraste), b, LP, HP | HP protège les cœurs ; sans HP, les étoiles grossissent | total, à la main, plusieurs passes | L (choix fixe de l'utilisateur : GHS_1 à la main, GHS_2, GHS_3_fond) |
| MAS (MultiscaleAdaptiveStretch, PixInsight, déc. 2025) | étirement natif multi-échelle vers une cible de fond ; « dynamic range compression » pour garder le profil gaussien des étoiles ; restauration du contraste ; saturation en option | conçu pour étirer fort sans déformer les étoiles (avis d'utilisateurs, docs Starlust) | une passe, quelques curseurs, reproductible | RGB, chemin principal (E12 en LRGB) depuis le 5 octobre 2026 |
| Statistical Stretch (SetiAstro) | point noir = médiane − sigma × 1,4826 × MAD, puis fonction de transfert vers une médiane cible (0,25) | pas de protection des hautes lumières : étoiles plus grosses, cœurs blancs | automatique | option, à la place de MAS sur le RGB |
| EZ Soft Stretch (darkarchon, EZ Processing Suite reprise par Elveteek, v0.5 janvier 2026) | HistogramTransformation : point noir trouvé dans l'histogramme (Aggressiveness), fonction de transfert vers Target Median moins Expand Low, Expand Low remonte les ombres | même famille que Statistical Stretch | automatique, curseurs, aperçu | option Opt_EZ_Soft_Stretch (P4, demande de l'utilisateur) : Target Median 0,15, Expand Low 0,05, Aggressiveness 5 |

MAS ou GHS sur L et les canaux narrowband (sources relues le 8 octobre 2026, détail dans `sources.md`) : pas de test publié ; forums : MAS donne un fond identique sur chaque canal (L, R, G, B, Ha, OIII, SII) et approche un GHS bien réglé, en plus simple ; utilisateurs d'images sans étoiles : GHS ou Statistical Stretch suffisent ; GHS règle mieux le contraste d'une luminance narrowband à histogramme étroit. Choix gardés : GHS sur L et les canaux (chemin principal), MAS_canaux en option rapide à comparer.

Option MAS_light (8 octobre 2026, tous les workflows, réglages de l'utilisateur) : MAS plus doux, Aggressiveness 0,15 au lieu de 0,70, saturation 0,50 au lieu de 0,75, le reste identique ; à la place de MAS quand l'image sort trop claire ou trop saturée (cas NGC 253).

Avec ou sans étoiles :
- Avec étoiles : les étoiles sont les pixels les plus clairs ; une fonction de transfert (Statistical Stretch, EZ, HistogramTransformation) les fait grossir et blanchit leur cœur (couleur perdue). GHS avec HP ou MAS limitent cet effet.
- Sans étoiles (SXT en linéaire) : n'importe quel étirement va pour la galaxie ; les étoiles sont étirées à part (Star Stretch). RC Astro conseille de retirer les étoiles avant un étirement GHS ou arcsinh. Choix actuel de l'utilisateur (5 octobre 2026) : L sans étoiles étirée par GHS, RGB étiré AVEC étoiles par MAS, étoiles du RGB remises à la fin (variante ci-dessous).

Conseil donné d'abord (dépassé, gardé pour mémoire) : garder GHS sur L ; tester Opt_MAS sur le RGB à la place de Statistical Stretch, même cible de fond que L (0,10 à 0,12), saturation de MAS coupée sur les galaxies à cœur brillant ; puis tester MAS sur L à la place de GHS_1 seulement. Ne pas utiliser EZ Soft Stretch.

Variante proposée par l'utilisateur (5 octobre 2026), ADOPTÉE : c'est le process actuel des workflows LRGB et LHaRGB (validé en LRGB par l'utilisateur) : RGB étiré par MAS AVEC étoiles, puis SXT Unscreen (RGB_stars) ; L : SXT en linéaire, GHS sur L sans étoiles ; LRGB sur les deux images sans étoiles ; RGB_stars remises à la fin (Etoiles_screen). Avantages : L étirée librement (pas de HP à gérer), étoiles d'une seule source, couleur gardée par MAS, plus de souci de cohérence L/RGB dans les étoiles. Risques : étoiles moins fines et plus bruitées que celles de L (moins de signal dans le RGB), étoiles faibles de L absentes ; SXT peut prendre des nœuds HII ou des amas compacts de la galaxie pour des étoiles (retirés de L, rendus par RGB_stars, moins nets) ; luminosité des étoiles à doser (Etoiles_grosses, Etoiles_reduites).

## Accentuation finale (« boost de sharp ») : outils

Question de l'utilisateur (5 octobre 2026). Option Opt_Sharp_USM (UnsharpMask sous masque, P6) : supprimée de tous les workflows (galaxies le 18 octobre, narrowband le 20 octobre 2026). Chemin principal (tous les workflows ; en galaxies aussi en rapide, Sharp_MMT dans R_C_Fin_rapide sous le masque) : C_Sharp_MMT = Masque_L, script Sharp_MMT.js (instance MMT donnée par l'utilisateur : 5 couches, couches 2 à 4 biais +0,04), Masque_retirer, juste avant NXT_final.
- Sur l'image SANS étoiles, étirée, sous masque de luminance (masque_L), en fin de P6 (après C_Finition, avant NXT_final) ; jamais sur RGB_stars.
- MultiscaleMedianTransform (MMT) : petites couches (2 à 4) avec un léger biais (+0,03 à +0,05), couche 1 laissée (bruit) ; peu d'anneaux. Brecher l'utilise à la place d'une seconde passe de BXT (critique LRGB, sources 22 et 31).
- MultiscaleLinearTransform (MLT) : même principe, biais un peu plus forts possibles, plus d'anneaux qu'MMT.
- UnsharpMask : classique (écart type 1,5 à 2,5 px, amount 0,2 à 0,4, deringing) sous masque ; halos si trop fort (Chaotic Nebula, Light Vortex).
- Pas BlurXTerminator : données linéaires seulement (RC Astro, AI4), déjà fait en P3.
- LHE et HDRMT (déjà dans P6) donnent du contraste local, pas de l'accentuation fine.

## Réduction d'étoiles Bill Blanshan
Trois formules PixelMath (version 2) qui réduisent les étoiles sans toucher au fond. Elles s'appliquent à la fin, sur l'image étirée avec étoiles, à tous les workflows.

La réduction se fait après la recombinaison, avec la vue sans étoiles comme référence.

Vue sans étoiles nommée **starless** ; PixelMath, _Use a single RGB/K expression_ , formule et _Symbols_ , appliqué sur l'image avec étoiles. Dans les icônes : `Etoiles_reduites` fait la recombinaison et la méthode Transfer en une fois (S = 0,20). Avec aperçu : script StarReduction.

### 1. Méthode Transfer
La plus polyvalente. Baisse **S** (0,15 par défaut) pour réduire davantage.

RGB/K`S=0.15; Img1=starless; f1= ~((~mtf(~S,$T)/~mtf(~S,Img1))*~Img1); max(Img1,f1)`

Symbols`S, Img1, f1`

### 2. Méthode Halo
Réduit surtout les halos autour des étoiles brillantes. Même réglage avec **S**.

RGB/K`S=0.15; Img1=starless; f2= ((~(~$T/~Img1)-~(~mtf(~S,$T)/~mtf(~S,Img1)))*~Img1); f3= (~(~$T/~Img1)-~(~mtf(~S,$T)/~mtf(~S,Img1))); max(Img1,$T-mean(f2,f3))`

Symbols`S, Img1, f2, f3`

### 3. Méthode Star
**I** : nombre d'itérations, de 1 à 3. **M** : 1 = forte, 2 = modérée, 3 = douce.

RGB/K`Img1=starless; I=1; M=1; E1= $T*~(~(Img1/$T)*~$T); E2= max(E1,($T*E1)+(E1*~E1)); E3= E1*~(~(Img1/E1)*~E1); E4= max(E3,($T*E3)+(E3*~E3)); E5= E3*~(~(Img1/E3)*~E3); E6= max(E5,($T*E5)+(E5*~E5)); E7= iif(I==1,E1,iif(I==2,E3,E5)); E8= iif(I==1,E2,iif(I==2,E4,E6)); E9= mean( $T-($T-iif(I==1,E2,iif(I==2,E4,E6))), $T*~($T-iif(I==1,E2,iif(I==2,E4,E6)))); max(Img1,iif(M==1,E7,iif(M==2,E8,E9)))`

Symbols`I, M, Img1, E1, E2, E3, E4, E5, E6, E7, E8, E9`

## Masques
L'image sans étoiles remplace la plupart des masques. Le seul vraiment utile : le masque de luminance pour les courbes et LHE (icône Masque_L). Blanc = effet complet, noir = protégé.

### Quand en utiliser un
Étape| Masque| Lequel  
---|---|---  
Linéaire : BXT, NXT, SPFC, MGC, SPCC, étirement| Non| —  
SXT sur une galaxie au cœur très compact| Parfois| Zone noire sur le cœur : RC Astro indique que les zones masquées ne sont pas retirées  
LHE (contraste local)| **Oui**|  Masque de luminance (Masque_L) ou RangeSelection : le fond bruité ne prend pas de contraste  
Courbes de saturation et de teinte| Conseillé| Masque de luminance ; masque couleur pour une seule teinte (magenta, cyan d'O)  
HDRMultiscaleTransform| Non| Option _Lightness mask_ intégrée, cochée dans l'icône  
Éclaircir une galaxie ou une zone précise| Utile| GAME (ellipses ou forme libre, bords progressifs)  
Réduction d'étoiles, Halo-B-Gon| Non| Travail direct sur l'image d'étoiles seule  
  
### Masque de luminance en un clic : icône Masque_L
1. **Masque_L** (script [Masque_auto.js](https://github.com/clodoweg/PixInsight/blob/main/docs/process-icons/scripts/Masque_auto.js)), glissé sur l'image sans étoiles étirée : crée `masque_L` (luminance Rec. 709, fond sous **s** mis à 0, flou 2 px) et l'attache. **Masque_retirer** le détache et le ferme. Déjà dans C_Finition et les Boost.
2. **s = 0,14** (fond final 0,12–0,14) ; sinon s = fond + 0,01. Contrôle : fond de masque_L entre 0 et 0,05.

Masque_L`s = 0.14; max(0, (0.2126*$T[0] + 0.7152*$T[1] + 0.0722*$T[2] - s) / (1 - s))`

Masque_L_mono`s = 0.14; max(0, ($T - s) / (1 - s))`

L'effet suit la luminosité : avec s = 0,14, une zone à 0,20 reçoit 7 % de l'effet, un cœur à 0,80 en reçoit 77 %.

### Autres masques
  * **RangeSelection** (process) : garde une plage de niveaux (limites basse et haute), adoucie par Fuzziness et Smoothness. Pour isoler une nébuleuse du fond ou seulement les zones brillantes.
  * **ColorMask** (_Script › Utilities_ , livré avec PixInsight ; version de Mike Cranfield avec roue de teintes et aperçu STF) : masque par plage de teintes et de luminosité.
  * **GAME** (_Script › Utilities_) : masques dessinés, ellipses ou formes libres, avec dégradé.
  * **Masque d'étoiles** : l'image d'étoiles de SXT en gris, dilatée puis floutée.

## Règles d'or
#### L'ordre en linéaire
Gradient, BXT _Correct Only_ , SPCC, BXT complet, NXT. En narrowband, BXT sur la combinaison simple, avant tout mélange.

#### BXT d'abord
BXT avant toute réduction de bruit et avant le retrait des étoiles, jamais sur une image déjà étirée, et sans autre déconvolution en plus.

#### Quand retirer les étoiles
Galaxies : sur le RGB étiré juste après MAS (SXT_RGB_etire, avant LRGB), _Unscreen_ coché ; L : en linéaire (SXT_L_lineaire). Narrowband : en linéaire, _Unscreen_ décoché. La finition se fait sans étoiles.

#### Reproductibilité
Garde tes paramètres dans des ProcessIcons ou l'History Explorer pour pouvoir refaire le traitement.

#### Un seul alignement
Tous les filtres alignés sur la même référence dans WBPP : les combinaisons PixelMath en dépendent.

## Cœurs d'étoiles blancs ou de mauvaise couleur : RepairedHSVSeparation

Icônes Opt_Coeurs_etoiles, Opt_Etoiles_couleur, Opt_RepairedHSV et script Etoiles_couleur.js SUPPRIMÉS (demande de l'utilisateur, 5 octobre 2026) ; méthode gardée pour mémoire.

- Script livré avec PixInsight (Script › Utilities › RepairedHSVSeparation ; présence en 1.9.5 non vérifiée). Rien à installer.
- Sur un CLONE du RGB linéaire calibré, juste avant le premier étirement (dans nos workflows : après C_RGB_lineaire, avant MAS). Cocher la sortie « V - no repairs ». Sorties : H, Sv, V, Unrepaired V.
- ChannelCombination, espace HSV : H, Sv, puis V ou Unrepaired V (essayer les deux), Apply Global : nouvelle image, à étirer ensuite (MAS, étirement qui protège les hautes lumières : c'est le cas visé).
- Repair level : défaut d'abord (0,25 corrige trop peu, 0,75 délave). Résultats inégaux selon les sources (étoiles aux couleurs coupées).
- Contrôle : sonde 15×15 sur le cœur des étoiles brillantes de RGB_stars, avec et sans réparation.
- Autre piste aujourd'hui : Opt_Saturation_grosses (P4) sur RGB_stars (Etoiles_grosses et Etoiles_auto_etire supprimées des galaxies).
- **Nos icônes (sans fenêtre à remplir, script Etoiles_couleur.js)** : même principe, automatique. Masque des cœurs (rampe de 0,7·s à s, s = seuil × luminance max) ; couleur du halo par convolution normalisée : flou gaussien (sigma = rayon) de (1 − m)·RGB, rapport R:G:B = canal flouté / moyenne des trois ; dans les cœurs, luminance gardée (× plafond) avec ce rapport, canal le plus fort plafonné à 1. Testé sur une étoile simulée (couleur 1 : 0,75 : 0,5, cœur écrêté) : cœur rendu 1 : 0,79 : 0,55.
  - **Opt_Coeurs_etoiles** (P4, avant MAS, RGB linéaire) : seuil 0,50, rayon 8, plafond 1, pas de saturation. Pas en rapide.
  - **Opt_Etoiles_couleur** (P7, RGB_stars avant Etoiles_screen) : seuil 0,80, rayon 6, plafond 0,85, ColorSaturation 1,0.
  - Limite : un cœur saturé plus large que le rayon garde du blanc au centre (rayon plus grand).
- **Opt_RepairedHSV** (P4, avant MAS, pas en rapide) : icône Script du script officiel, `$PXI_SRCDIR/scripts/misc/RepairedHSVSeparation.js` (dépôt PJSR, src/scripts/misc ; Bob Andersson, v1.0.3). Toujours avec sa fenêtre, sur l'image ACTIVE, sans paramètres d'icône (réglages gardés dans Settings). Réglages : Clip Shadows 0, Repair level 0,5 (WhiteClips, défaut ; seuil au-dessus duquel les pixels sont « non linéaires » et réparés), Max Repair Radius 16. Case « Repaired RGB » : le script fait lui-même ChannelCombination HSV et crée `<image>_Repaired_RGB` (pas besoin de recombiner à la main).

## Réduction des grosses étoiles sans anneau sombre (Etoiles_grosses)

État au 20 octobre 2026 : Opt_Etoiles_grosses n'existe plus dans aucun workflow (galaxies le 18 octobre, narrowband le 20 octobre 2026) ; le script reste dans le dépôt, inutilisé. Historique ci-dessous.

Opt_Etoiles_grosses supprimée des galaxies puis remise en option P7 (LRGB et LHaRGB, demande de l'utilisateur, 5 octobre 2026).

- Anneau noir autour des grosses étoiles (retour de l'utilisateur, 5 octobre 2026) : sous le masque, mtf(force, Y)/Y divise le halo FAIBLE par 2 environ (mtf(0,7, x) ≈ 0,43 x pour x petit), et juste au-delà du bord du masque le halo reste intact : la luminosité remonte en s'éloignant de l'étoile.
- Correction : poids w = (Y − 0,10)/0,70 borné à [0, 1] (halo sous 0,10 jamais touché, réduction complète au-dessus de 0,80), masque plus étendu (etendue 12), force par défaut 0,80, limitée à 0,85 (au-delà, Y' n'est plus croissante en Y : anneau). Vérifié sur des profils d'étoiles simulés (halo double exponentielle, bord de masque gaussien) : remontée relative 9 % par pixel avant, 0 à 0,8 % après.

## Continuum de H calculé automatiquement (Continuum_rapide, LHaRGB)

SCRIPT ET ICÔNE SUPPRIMÉS (l'utilisateur n'a pas aimé, 5 octobre 2026) : LHaRGB fait Continuum_auto (SetiAstro) puis CombineHaWithRGB. Méthode gardée pour mémoire.

Demande de l'utilisateur (5 octobre 2026) : faire le continuum en mode rapide, sans la fenêtre de ContinuumSubtraction (SetiAstro).
- Méthode de référence : PhotometricContinuumSubtraction (Charles Hagen, NightPhotons, code v1.4.2 lu) : flux des étoiles mesurés par DynamicPSF dans les deux images, régression PAR L'ORIGINE robuste (IRLS, poids de Tukey c = 4,685) du flux étroit sur le flux large, k = Σ w·x·y / Σ w·x² ; soustraction NB − k·(BB − méd(BB)).
- Notre version (script Continuum_rapide.js) : pas de DynamicPSF ; pixels des copies réduites 4 fois (moyenne) au-dessus de 15 σ du fond de R et sous 0,8 (étoiles et galaxie, continuum), x = R − méd R, y = H − méd H ; départ k = médiane des y/x, puis IRLS Tukey ; les régions HII (excès de H) sont rejetées comme aberrantes. Simulation (étoiles + régions HII, k vrai 0,22) : k trouvé 0,2199 ; moindres carrés simples 0,235 (biaisés par HII). Non vérifié sur de vraies images.
- Autre script vu : PI_ContinuumSubtraction (A. Reinartz) : Q théorique = (Wn·Tn)/(Wc·Tc), réglé à l'œil en pratique.

## CombineHaWithRGB (Toolbox, Jürgen Terpe) : ce qu'il fait

Code de CombineHaToRGB.js (paquet du 24 août 2026) et sa documentation lus : H Alpha à donner = sortie de ContinuumSubtraction (HaNB). Rouge : `combine(R, Q·(Ha − MED), op_screen())` sur les pixels au-dessus de la médiane de Ha (Q = Amount, 2,0 ; 1,5 à 2,5 conseillé) ; bleu : + Beta × Q·(Ha − MED) (Hβ, 0 par défaut) ; Background : abaisse les ombres de Ha (bruit rouge) ; Sigma : flou gaussien de Ha. Pour images linéaires ; masque d'étoiles possible, sinon images sans étoiles conseillées.

Équivalence Ha_screen / CombineHaWithRGB (vérifiée sur le code) : même PixelMath (`combine(R, Q·(Ha − MED) si Ha > MED, op_screen())`, MED = médiane de HaNB, Q = Amount 2,0, B + Beta·… avec Beta 0). Le script passe d'abord une courbe Akima sur Ha (points 0 ; Background·MED → 0 ; 2·MED → 2·MED ; 0,75 ; 1) : calculée, avec Background 0,015 elle s'écarte de l'identité de moins de 1,5 % de MED (0,5 MED → 0,487 MED ; MED → 0,992 MED), donc négligeable ; non reproduite. CombineHaWithRGB glissé sur une image échoue (« Invalid view update request: The image is already being processed », ligne 518 : finalView.beginProcess() sur la vue cible), retour de l'utilisateur.

Ha_screen, écriture (retour de l'utilisateur, 5 octobre 2026) : `combine($T[0], …, op_screen())` refusé par PixelMath (« combine() argument #1: Must be an image reference »). Écrit en clair : h = min(1, Q·(HaNB − méd) si HaNB > méd) (le script tronque aussi son image Ha à [0, 1]) ; R' = 1 − (1 − R)·(1 − h) = screen ; même résultat.

R_C_Ha_rapide → R_C_Ha_RGB_rapide (19 octobre 2026, retour de l'utilisateur) : CombineHaWithRGB DANS un conteneur glissé échoue encore (ligne 518 « already being processed », puis « MainView::EndUpdate(): Invalid view update termination ») ; seul, glissé, il marche. Le rapide reprend donc son calcul en PixelMath natif, une expression par canal : R = 1 − (1 − R)·(1 − min(1, Q·max(0, HaNB − méd))), G inchangé, B + Beta·Q·max(0, HaNB − méd) (Q = 2, Beta = 0,2 : formule du bleu lue dans la console du script) ; courbe Background non reproduite.

## Retouche finale façon Lightroom : Look_Lightroom (8 octobre 2026)

Demande de l'utilisateur : « Je veux qu'on le fasse pour tous les workflow et que tout puisse être mis avec un masque de luminance ça doit être une option du script. Pareil pour les valeurs par défaut ». Option P7 de tous les workflows, avant ICC_sRGB et Export_TIFF, script `Look_Lightroom.js` (fenêtre : 4 curseurs de -100 à +100, masque oui/non, seuil s, flou). Correspondances APPROCHÉES (formules d'Adobe non publiées, valeurs choisies, non vérifiées) : Hautes lumières h -> courbe de luminosité CIE L* (0,75 -> 0,75 + 0,08·h/100 ; 0,90 -> 0,90 + 0,05·h/100) ; Blancs b -> 0,90 -> + 0,05·b/100, 0,97 -> 0,97 + 0,025·b/100 ; Température t -> R × (1 + 0,003·t), B × (1 − 0,003·t) ; Teinte n -> G × (1 − 0,0015·n). Défauts -50, +50, +10, +20 ; masque de luminance (fond coupé sous 0,14, flou 2 px) coché par défaut pour garder le fond neutre. Copie puis recopie (Ctrl+Z) ; dans un conteneur glissé, traitement direct sans masque. Sources : docs/sources.md, « Réglages façon Lightroom ».

Place (9 octobre 2026, l'utilisateur : « Je vais faire ce process avant de mettre les étoiles ») : option sur l'image SANS étoiles finie, après Fond_desature et Fond_auto, juste avant Etoiles_screen, dans les 5 workflows ; les étoiles ne sont donc ni réchauffées ni écrêtées par Blancs.

Masque décoché par défaut (9 octobre 2026, l'utilisateur : « ca ne touche que la partie claire de l'image, je veux que ca touche toute l'image ») : Température et Teinte agissent sur toute l'image (fond compris) ; Hautes lumières et Blancs ne changent par nature que les tons clairs (comme dans Lightroom). Masque en option dans la fenêtre.

Réglages Camera Raw (9 octobre 2026, capture de l'utilisateur : « en fait je veux que mon script fasse ca a partir de photoshop ») : Exposition +0,25, Contraste 0, Tons clairs -100, Tons foncés 0, Blancs +50, Noirs 0, Température +10, Teinte 0 (Vibrance, Saturation 0). Look_Lightroom a maintenant les 8 curseurs (défauts = ces valeurs). Ordre : balance des blancs, exposition (gain 2^IL en lumière linéaire gamma 2,2, épaule douce, 1 reste 1), une courbe de luminosité (noirs vers 0,03-0,10, tons foncés 0,10-0,25, contraste en S, tons clairs 0,75-0,90, blancs 0,90-0,97). Correspondances au jugé, non vérifiées ; Vibrance et Saturation non reprises (0).

## Fond marbré de taches de couleur (23 octobre 2026)

Demande de l'utilisateur (Leo Triplet, RGB étiré sans étoiles marbré de rouge et de bleu après GraXpert) : « comment faire quand le fond noir de la photo n'est pas homogène », puis « rajoute moi un option special oui ». Diagnostic : après GraXpert, ce n'est plus un gradient mais du bruit de couleur à grande échelle (flats, temps de pose). En LRGB, le détail vient de L : la couleur du fond du RGB peut être lissée fort. Option P4 `Opt_Taches_fond` (LRGB, LHaRGB, après CloneStamp, avant LRGB) : script Taches_fond.js, chaque canal = Y + (B − YB) dans le fond (B = résidu de MultiscaleLinearTransform après 6 couches, Y et YB luminances), poids 1 sous fond + 0,05, 0 au-dessus de fond + 0,20 ; luminosité inchangée. Prévention en linéaire : NXT 0,90 sur le RGB, vérifier les flats. Non testé dans PixInsight.

## Boost_final : masque trop faible, réglages par workflow (7 novembre 2026)

Retour de l'utilisateur : « je trouve aussi que le Opt Boost FInal ne boost pas bcp. peut etre du au mask ». Analyse : masque = ((L − 0,20)/0,80)² : L 0,30 -> 2 %, 0,40 -> 6 %, 0,50 -> 14 %, 0,80 -> 56 % ; les bras et le halo ne recevaient que 2 à 15 % des courbes c et S (montée 0,075 au milieu). Puis, à la remarque de l'utilisateur (« A mon avis ca doit différé suivant les LRGB, LHARGB et tous les SHO ou HOO ») et à son « oui » :
- LRGB, LHaRGB : masque tiré de L sans étoiles, s 0,15, gamma 1 (L 0,30 -> 18 %, 0,50 -> 41 %, 0,80 -> 76 %) ; même réglage pour les deux (galaxie compacte, fond vers 0,12) ; régions HII qui saturent en LHaRGB -> Boost_final_doux.
- SHO, RGB + SHO : masque tiré de l'image sans étoiles, luminosité = MOYENNE (R + G + B)/3 (la luminance Rec. 709 ne donne que 7 % au bleu : l'OIII bleu ou turquoise restait hors du masque), s 0,20 (nébuleuse dans tout le champ, bruit de couleur du fond plus fort), gamma 1.
- HOO : idem, s 0,18 (l'OIII est la moitié de l'image).
Courbes inchangées. Choix de réglages de ma part, à juger sur les images ; non testé dans PixInsight.

## Option Lumiere_Photoshop (8 novembre 2026)

Demande de l'utilisateur (capture de son calque Lumière dans Photoshop : Exposition 0, Contraste 0, Tons clairs -50, Tons foncés 0, Blancs +50, Noirs 0) : « tu serais faire une option a la fin (pour tous les process) qui imite Photoshop Lumiere ». Option P7 `Opt_Lumiere_Photoshop` des 5 workflows, après Contraste_GHS, avant ICC_sRGB et les exports : script Look_Lightroom.js (voir « Réglages façon Lightroom » plus haut) avec ces valeurs, Température et Teinte 0, sans masque. Correspondances APPROCHÉES : les formules d'Adobe ne sont pas publiées, mêmes chiffres ne veut pas dire même rendu. Non testé.
Correction du voile (8 novembre 2026, capture de son calque « Clarté et correction du voile » : Clarté 0, Correction du voile +25 ; « je veux aussi le correction du voile ») : paramètre `voile` de Look_Lightroom.js (-100 à +100, 0 par défaut), étape faite AVANT la balance et la courbe (le calque est sous Lumière dans Photoshop). Approximation du Dehaze d'Adobe (formule non publiée ; idée du « canal sombre », choix de ma part) : V = min(R, G, B) lissé (gaussienne 8 px) ; + : ($T − a·V)/(1 − a·V), a = voile/100 ; − : $T·(1 − a·V) + a·V. Exemple a = 0,25 : fond 0,12 (V 0,11) -> 0,095 ; galaxie R 0,60 / B 0,45 -> 0,55 / 0,38 (contraste et saturation montés). Opt_Lumiere_Photoshop : voile 25. Non testé.
Contraste linéaire (8 novembre 2026, capture de son calque Courbes, préréglage « Contraste linéaire (RVB) », sous les calques voile et Lumière ; « je veux aussi un equivalent du contraste lineaire de photoshop ») : paramètre `contrasteLineaire` de Look_Lightroom.js (case dans la fenêtre), étape faite EN PREMIER : CurvesTransformation canal RGB/K, points 0/0, 0,305/0,286, 0,694/0,713, 1/1 (préréglage linear_contrast de FFmpeg, libavfilter/vf_curves.c, repris des préréglages de Photoshop ; points mesurés sur la capture : 0,31/0,29 et 0,69/0,72, cohérents), spline cubique (Akima si l'identifiant n'existe pas). Vrai dans Opt_Lumiere_Photoshop.
Trois options séparées (8 novembre 2026, demande de l'utilisateur : « Mais je veux pouvoir choisir si je fais les 1, 2 ou 3. Je veux pas forcement tout a chaque fois ») : Opt_Courbes_Photoshop (contrasteLineaire seul), Opt_Voile_Photoshop (voile 25 seul), Opt_Lumiere_Photoshop (Tons clairs -50, Blancs +50 seuls), dans l'ordre des calques, P7 options des 5 workflows. Même script Look_Lightroom.js.

## Couleur sélective (profils SHO de l'utilisateur, 8 novembre 2026)

Demande de l'utilisateur (trois fichiers Photoshop SHO.asv, SHO_2.asv, SHO_3.asv) : « je veux que tu me fasse 3 script optionel qui font l'équivalent de couleur selective a partir des 3 profiles ». Format .asv lu (84 octets) : version 1, méthode 0 (relative), 10 jeux de 4 entiers signés 16 bits gros-boutistes (cyan, magenta, jaune, noir), le premier réservé, puis rouges, jaunes, verts, cyans, bleus, magentas, blancs, neutres, noirs (ordre de la spécification des formats de fichiers Adobe, de mémoire ; cohérent avec les valeurs lues). Profils :
- SHO : rouges -25,+25,0,0 ; jaunes -50,+50,0,0 ; verts -50,+50,0,0 ; cyans 0,0,-50,0.
- SHO_2 : rouges -25,+25 ; jaunes -25,+25 ; verts -50,+50 ; cyans 0,0,-50.
- SHO_3 : rouges 0 ; jaunes -25,+25 ; verts -50,+50 ; cyans 0,0,-50.
Script Couleur_selective.js, formule reconstituée (Adobe ne la publie pas ; méthode des réimplémentations courantes, choix de ma part) : poids par gamme tirés de max, moyen, min de R, G, B ; d = ((−1 − a)·k − a)·(1 − v) en relatif, borné. Vérifié hors PixInsight (Node.js) : vert 0,2/0,6/0,2 -> 0,36/0,52/0,20 ; vert-jaune 0,50/0,55/0,20 -> 0,59/0,47/0,20 (or) ; cyan 0,2/0,5/0,6 -> 0,2/0,5/0,66 ; gris inchangé. Options P7 Opt_Couleur_selective_SHO, _SHO_2, _SHO_3 en SHO et RGB + SHO, après les options Photoshop. Non testé dans PixInsight.
Lumière trop faible (8 novembre 2026, retour de l'utilisateur : « le lumière ne fonctionne pas. l'effet est tres faible ») : avec l'ancienne courbe, Tons clairs -50 abaissait 0,75 de 0,04 seulement et Blancs +50 remontait 0,97 de 0,0125 (effets qui s'annulaient vers 0,90). Nouvelle courbe (Look_Lightroom.js, lrCourbe), environ 2,5 fois plus forte, tons clairs sur 0,62 à 0,88 : Tons clairs h : 0,62 + 0,10h, 0,75 + 0,20h, 0,88 + 0,12h ; Blancs b : 0,88 + 0,06b, 0,95 + 0,05b ; Tons foncés f : 0,12 + 0,08f, 0,25 + 0,12f ; Noirs n : 0,03 + 0,03n ; Contraste c : ±0,06 à 0,25 et 0,75. Avec -50 / +50 : 0,62 -> 0,57, 0,75 -> 0,65, 0,88 -> 0,85, 0,95 -> 0,975. Valeurs choisies (formules d'Adobe non publiées), à juger sur l'image.
Masque de Boost_final SIMPLE (8 novembre 2026, demande de l'utilisateur : « Opt_Boost_final doit avec un mask de luminance simple (juste extraction de la couche de luminance) , pareil pour Opt_Boost_final_doux. et ce, pour tous les process ») : un seul masque pour Boost_final et Boost_final_doux dans les 5 workflows (Masque_luminance_creer) : luminance Y (Rec. 709) de l'image elle-même, s 0, gamma 1, sans flou, sans source L ni retrait des étoiles de RGB_stars. Remplace les réglages par workflow du 7 novembre ci-dessus. Conséquence : les étoiles claires sont dans le masque (étoiles colorées un peu plus saturées) et le fond reçoit environ 10 à 15 % du boost.

## Fond_desature trop brut en narrowband (10 novembre 2026)

Retour de l'utilisateur (captures avant / après sur une nébuleuse SHO) : « pour les SHO parfois a la fin j'ai des teintes colorée persistantes et le script desaturation (qui fonctionne a merveille sur les galaxies en LRGB) est trop fort ici, il est trop brut avec des demarquations trop franches dans son application ». Cause : rampe étroite (fond + 0,03 à + 0,08) et masque à peine lissé (3 px) : la désaturation passe de 100 % à 0 % sur 0,05 de luminance en suivant le détail fin, d'où des frontières grises nettes autour des voiles. Fait : paramètres `force` (désaturation maximale, 1 par défaut) et `lisse` (rampe en S 3w² − 2w³) dans Fond_desature.js ; narrowband (SHO, RGB + SHO, HOO, chemin principal et rapides) : debut 0,02, fin 0,20, flou 12, force 0,70, lisse. Galaxies inchangées. Valeurs choisies, non testées.
Dégradé autour de la nébuleuse (11 novembre 2026, retour de l'utilisateur sur la version du 10 : « il en fait pas trop sur le rouge la ? », puis « bof ca fait toujours trop. Est ce que l'on peut faire un degradé sur l'effet ? ca sera plus fort sur le fond et de moins en moins fort quand le fond se rapprochera de la nebuleuse? (tjrs que sur les SHO, HOO, etc) ») : paramètre `portee` (px) de Fond_desature.js : luminance lissée par une gaussienne de sigma portee (fond_prox) ; wp = rampe en S de fond_prox entre fond + debut et fond + fin ; désaturation = force × (1 − w local) × (1 − wp) (anti-violet aussi × (1 − wp)). Loin de la nébuleuse : effet entier ; près : effet réduit progressivement ; sur la nébuleuse : rien. Narrowband : debut 0,02, fin 0,12, flou 8, force 0,80, portee 60. Exemple fond 0,10 : fond lointain désaturé à 80 %, zone où la luminance lissée atteint 0,17 (bord de nébuleuse) à 40 %. Gaussienne de sigma 60 sur une image de 61 Mpx : peut prendre du temps. Non testé.

## Température de Photoshop mesurée (11 novembre 2026)

Demande de l'utilisateur (capture du calque Couleur et vibrance, Température +5) : « je veux un script a la fin qui puisse augmenter de +5 et un autre de +10 la temperature exactement de la meme facon que photoshop ». Formule d'Adobe non publiée : MESURE. Mire 16 bits (729 cases : R, G, B de 0 à 1 par pas de 1/8, cases de 24 px ; dégradé gris de 648 niveaux en bas) passée par l'utilisateur dans Photoshop à +5 et +10 (fichiers dans docs/process-icons/profils/mesure_temperature/). Constats : gris 0,50 -> 0,537 / 0,521 / 0,497 (+5) et 0,571 / 0,540 / 0,493 (+10) ; 0 et 1 inchangés ; les canaux ne sont PAS traités séparément (vert pur 0/1/0 -> 0,209/1/0,096 à +5) ; une matrice 3 × 3 en lumière linéaire ne suffit pas (erreur max 0,04). Méthode retenue : table 3D 9 × 9 × 9 des cases mesurées, interpolation trilinéaire (Temperature_PS.js, calcul en JavaScript par blocs de 128 lignes). Contrôle sur le dégradé gris (non utilisé pour construire la table) : écart moyen 0,0003 / max 0,0028 (+5), 0,0006 / 0,0044 (+10) ; 1/255 = 0,0039. Couleurs entre les cases : interpolées, non contrôlées. Image en sRGB. Temps de calcul sur 61 Mpx : inconnu (boucle JavaScript). Non testé dans PixInsight.

## Correction du voile (Dehaze) d'Adobe : ce qu'on sait, et Voile_PS (11 novembre 2026)

Demandes de l'utilisateur : « tu sais ce que fait l'option reduction du voile dans photoshop ou lightroom? », « et si cherches partout sur internet pour trouver ce que fait cet algo? », puis « oui, a +20 ».
Recherche : Adobe n'a pas publié le code de Dehaze (forum Adobe : aucun détail technique publié ; outil développé par Eric Chan). Adobe le décrit comme fondé sur un modèle physique de la transmission de la lumière (absorption, diffusion). Brevets d'Adobe (lien avec Lightroom non confirmé) : US9508126B2 (Yang, Wang, déposé en février 2015, deux mois avant Dehaze dans Lightroom) : modèle I = J·t + A(1 − t), J = (I − A)/t + A, calcul en sRGB LINÉAIRE « pour réduire les dominantes bleues », t borné puis lissé par zones et affiné (filtre bilatéral joint ou guidé) ; US9508129B1 : canal sombre (He et al. 2009), zone 15 × 15 pour 256 px, A = pixel le plus clair du canal sombre, borne inférieure t0. Un utilisateur du forum DL-C pense que le curseur règle le coefficient de diffusion (non confirmé).
Voile_PS.js : décodage sRGB exact ; D = min(R, G, B) linéaire lissé (gaussienne, rayon 15 px, à la place du filtre minimum + filtre guidé) ; A = maximum de D lissé (gris, borné à [0,5 ; 1]) ; t = max(t0 = 0,10 ; 1 − ω·D/A), ω = force/100 ; J borné, réencodé. Exemples à +20 (calcul hors PixInsight) : fond 0,10 -> 0,086 ; rouge 0,50/0,20/0,15 -> 0,50/0,19/0,13 ; bleu 0,30/0,45/0,60 -> 0,27/0,44/0,59. Option P7 Voile_PS (force 20) en SHO, RGB + SHO et HOO. Correspondance force / curseur Photoshop NON calée : à mesurer sur une image de l'utilisateur avant / après Photoshop +20.
Calage de Voile_PS (11 novembre 2026, deux JPEG 1631 × 2000 de l'utilisateur, sans commentaire : la plus sombre est l'« après » ; copies dans docs/process-icons/profils/mesure_voile/). Sans rien faire : écart moyen 0,0144. Mesures (Python, scipy) : une courbe globale par canal ne reproduit que 43 % de la variation (R²) : l'effet est en partie local ; variation moyenne R/G/B −0,006 / −0,017 / −0,017 (le rouge baisse moins). Modèle J = (I − A)/t + A, t = max(0,1 ; 1 − ω·d), d = canal sombre normalisé min(I_c/A_c) lissé : meilleur en valeurs gamma qu'en linéaire ; plus le lissage est large, meilleur est le calage (1,8 % de la largeur : 0,0077 ; 7,4 % : 0,0071 avec A automatique) ; A automatique (99e centile par canal) : R² 0,49 (rouge trop baissé) ; A libre : A = 0,525 / 0,869 / 0,858 = 99e centile × (0,71 ; 1,08 ; 1,03), ω 0,153, R² 0,59, écart 0,0060. Retenu : ces facteurs, ω = 0,00765 × force. Implémentation JavaScript vérifiée hors PixInsight (Node.js, même image) : R² 0,594, écart 0,0060. Les 41 % restants : bruit et compression JPEG en partie (non chiffré), partie locale non modélisée. Une seule image et une seule force : à revérifier sur d'autres.
Voile_PS sans rouge ajouté (12 novembre 2026, demande de l'utilisateur : « mais je ne veux pas que le voile rajoute du rouge ») : sur l'image de calage, la version canal par canal (calée sur Photoshop) monte la part du rouge d'environ 2 % (variation moyenne R/G/B −0,006 / −0,016 / −0,015). Paramètre `couleur` (0 par défaut) : 0 = voile retiré sur la luminance Y seule, avec A_Y = 0,2126 A_R + 0,7152 A_G + 0,0722 A_B et le même t ; R, G, B multipliés par Y'/Y (teinte et saturation gardées ; variation moyenne −0,015 / −0,014 / −0,016) ; 1 = version Photoshop ; entre les deux : mélange. Vérifié hors PixInsight (Node.js).

## Retirer le magenta (12 novembre 2026)

Demande de l'utilisateur (capture d'une nébuleuse SHO, vue tmp_PS, zones violettes dans le bleu et dans la bulle de droite) : « je veux un scxript qui retire le majenta qu'il y a comme sur cette photo ». Méthode classique « inverser, SCNR vert, inverser » écrite directement : dans l'image inversée, SCNR Maximum Neutral donne g' = min(g, max(r, b)), soit dans l'image normale G' = max(G, min(R, B)) : seul le vert manquant entre R et B est rendu, un bleu (R < G) ou un rouge (B < G) ne bouge pas ; variante Average Neutral : G' = max(G, (R + B)/2), plus forte. Script Magenta_moins.js (force 0,80, méthode min ; fenêtre avec Aperçu) ; option P7 Opt_Magenta_moins en SHO, RGB + SHO et HOO. Non testé dans PixInsight.

### Fond homogène sous un seuil (5 décembre 2026)

Demande de l'utilisateur : « je voudrais savoir comment homogeniser le fond du ciel (en luminance et ou en chrominance) en dessous d'une certaines valeur (genre 0.10) », puis « oui en option pour tous les process icones ». Option P7 `Opt_Fond_homogene` dans les 6 workflows (LRGB, LHaRGB, RGB + SHO, SHO, HOO, RGB + HOO), juste avant Fond_desature, sur l'image étirée sans étoiles ; chemin principal inchangé. Script Fond_homogene.js : copie floutée B (résidu de MultiscaleLinearTransform après 6 couches, comme Taches_fond) ; poids w = 1 sous seuil − transition/2, 0 au-dessus de seuil + transition/2, lu sur la luminance YB de la copie floutée (limite lisse), × force. Modes : luminosite `$T + (YB − Y)w`, couleur `$T + ((B − YB) − ($T − Y))w`, tout `$T + (B − $T)w`. Réglages de l'icône : tout, seuil 0,10 (ABSOLU, pas relatif au fond mesuré comme Fond_desature et Taches_fond), transition 0,04, force 0,80, couches 6. Fenêtre avec Aperçu. Si le fond a de grandes taches rouges (gradient), corriger d'abord en linéaire (GradientCorrection, DBE). Non testé dans PixInsight.
