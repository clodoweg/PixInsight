# Organisation des icônes : phase (colonne) et rôle de chaque étape.
# Rôle : 'core' = chemin principal ; 'opt' = option ; 'groupe:choix' = alternative (le choix par défaut va dans le chemin principal).
PHASES = ['Préparation', 'Gradient', 'Linéaire', 'Étirement', 'Couleur', 'Finition', 'Étoiles']
PHASE_NOTE = [
    "masters intégrés, recadrés et combinés",
    "image linéaire : retrait du gradient",
    "image linéaire : couleur, déconvolution, retrait des étoiles, bruit",
    "passage en non linéaire, même fond pour toutes les images",
    "combinaison finale et palette",
    "contraste et saturation sur l'image sans étoiles",
    "étoiles : étirement, recombinaison, réduction",
]

# phase propre à un workflow (prioritaire sur PHASE)
PHASE_PREFIX = {('SHO', 'Etoiles_NB_auto'): 3, ('SHO', 'Etoiles_NB_wainwright'): 3, ('HOO', 'Etoiles_NB_wainwright'): 3}
# options d'étoiles en phase 3, là où l'image d'étoiles est faite (demande de l'utilisateur, 20 octobre 2026) : SHO et HOO (NBtoRGB_stars, Etoiles_NB_auto
# en phase 3 aussi en HOO) ; RGB + SHO : toute la chaîne RGB_stars (MAS, SXT_RGB_etire, SCNR_etoiles_vert, Fermer_RGB, R_C_RGB_etoiles_rapide) en fin de phase 3
PHASE_PREFIX.update({(p, b): 3 for p in ('SHO', 'HOO') for b in ('Etoiles_NB_auto', 'SCNR_etoiles_vert', 'SCNR_etoiles_violet', 'Saturation_grosses')})
PHASE_PREFIX.update({(p, 'SCNR_SHO'): 7 for p in ('SHO', 'RSHO')})   # options P7 (14 novembre 2026)
PHASE_PREFIX.update({(p, b): 3 for p in ('RSHO', 'RHOO') for b in ('MAS', 'SXT_RGB_etire', 'SCNR_etoiles_vert', 'SCNR_etoiles_violet', 'Saturation_grosses', 'Fermer_RGB', 'C_RGB_etoiles_rapide')})   # SHO sans RGB : étoiles faites en phase 3 (demande de l'utilisateur, 20 octobre 2026)

PHASE = {
    'Renommer_auto': 1, 'LinearPatternSubtraction': 1, 'WBPP': 1, 'CC_auto': 1, 'DynamicCrop': 1, 'Combinaison_RGB': 1, 'DualBand_H': 1, 'DualBand_O': 1,
    'ImageSolver': 2, 'ImageSolver_seul': 2, 'SPFC_RGB_filtres': 2, 'SPFC_L': 2, 'SPFC_H': 2, 'SPFC_O': 2, 'SPFC_S': 2, 'MGC_MARS': 2, 'MGC_MARS_H': 2, 'MGC_MARS_O': 2,
    'GradientCorrection': 2, 'DBE': 2, 'LinearFit_ref_H': 2,
    'BXT_CorrectOnly': 3, 'Find_Background': 3, 'SPCC': 3, 'BXT_RGB': 3, 'BXT_L': 3, 'BXT_L_H': 3, 'BXT_NB': 3, 'Combinaison_SHO': 3, 'Combinaison_HOO': 3,
    'Continuum_auto': 3, 'H_dans_RGB': 3, 'H_dans_L': 3, 'NBRGBCombination': 3, 'SXT_lineaire': 3, 'SXT_RGB_lineaire': 3, 'SXT_L_etire': 4, 'Etoiles_LRGB_etire': 4, 'SXT_L_lineaire': 3, 'Etoiles_LRGB': 4,
    'Extraire_S': 3, 'Extraire_H': 3, 'Extraire_O': 3, 'Extraire_S_stars': 3, 'Extraire_H_stars': 3, 'Extraire_O_stars': 3,
    'NXT_RGB': 3, 'NXT_L': 3, 'NXT_H': 3, 'NXT_O_S': 3, 'NXT_NB': 3,
    'GHS_1_premier': 4, 'GHS_2_contraste': 4, 'GHS_3_fond': 4, 'Statistical_Stretch': 4, 'Star_Stretch': 4,
    'LRGB_ajout_L': 5, 'NBN_SHO': 5, 'NBN_HOO': 5, 'Foraxx_SHO': 5, 'Foraxx_HOO': 5, 'HOO_simple': 5, 'SHO_simple': 5, 'HOO_Hubble': 5,
    'Perfect_Palette_Picker': 5, 'NBColourMapper': 5, 'SCNR_SHO': 5, 'SCNR_RGB': 4, 'CloneStamp': 4, 'Taches_fond': 4, 'H_en_luminance': 5,
    'Masque_L': 6, 'Masque_retirer': 6, 'Courbes': 6, 'LHE': 6, 'LHE_fin': 6, 'Boost_finition_light': 6, 'Finition_saturee': 6, 'Boost_finition': 6, 'HDRMT_50': 6, 'HDRMT_eclat': 6, 'NXT_final': 6, 'HDRMT_40': 6, 'Mode_rapide': 1, 'Turbo_debut': 1, 'Turbo_fin': 4, 'Turbo_debut_graxpert': 1,  'Turbo_palette': 4, 'GraXpert': 2, 'Gradient_auto_graxpert_rapide': 2, 'Boost_final_doux': 7, 'C_Fin_rapide': 6, 'C_Etoiles_fond_rapide': 7, 'SXT_non_lineaire': 4, 'Gradient_auto_rapide': 2, 'Solver_auto': 1, 'C_Preparation_rapide': 1, 'C_RGB_rapide': 3, 'SXT_LRGB': 5, 'C_LRGB_rapide': 5, 'C_L_rapide': 3, 'STF': 3, 'C_RGB_couleur_rapide': 3, 'C_H_rapide': 3, 'C_RGB_fin_rapide': 3, 'HDRMT_30': 6, 'Nettoyage_sans_etoiles': 6, 'Contraste_GHS': 7, 'Voile_PS': 7, 'Magenta_moins': 7, 'Fond_homogene': 7, 'Temperature_PS_5': 7, 'Temperature_PS_10': 7, 'Couleur_selective_SHO': 7, 'Couleur_selective_SHO_2': 7, 'Couleur_selective_SHO_3': 7, 'ICC_sRGB': 7, 'Export_TIFF': 7, 'Export_Photoshop': 7, 'Lecture_Photoshop': 7, 'Fermer_tout': 7, 'NXT_final_doux': 6, 'NXT_final_fort': 6, 'Fond_auto': 7, 'Fond_auto_clair': 7, 'Boost_final': 7, 'Fond_desature': 7,
    'Etoiles_RGB': 7, 'Etoiles_HOO': 7, 'NB_to_RGB_Stars': 7, 'Etoiles_HOO_synth': 7, 'Etoiles_screen': 7, 'Etoiles_L': 7, 'CorrectMagentaStars': 7, 'LinearFit_etoiles': 7, 'Etoiles_NB_auto': 7, 'Look_Lightroom': 7,
    'Etoiles_reduites': 7, 'Fermer_RGB': 4, 'Fermer_L_stars': 3, 'Fermer_continuum': 3, 'Fermer_etoiles': 7, 'MT_etoiles': 7, 'Halo_B_Gon': 7, 'Etoiles_plafond': 7, 'Saturation_grosses': 4, 'EZ_Soft_Stretch': 4, 'C_P3_rapide': 3, 'Main_continuum': 3, 'C_Ha_RGB_rapide': 3, 'NXT_dernier': 7, 'Etoiles_grosses': 7, 'Lineaire_rapide': 3, 'SCNR_etoiles_vert': 4, 'SCNR_etoiles_violet': 4, 'SXT_RGB_etire': 4, 'Sharp_USM': 6, 'C_Sharp_MMT': 6, 'C_RGB_etire_rapide': 4, 'C_RGB_etoiles_rapide': 4, 'MAS_canaux': 4, 'C_MAS_canaux_rapide': 4, 'C_Stat_canaux_rapide': 4, 'C_Palette_rapide': 5, 'C_Lineaire_rapide': 3, 'Continuum_SHO': 3, 'Copie_RGB_continuum': 3, 'SXT_RGB_continuum': 3, 'C_Continuum_prep': 3, 'C_NB_renommer': 3, 'C_Continuum_fin': 3,
    'NBN_SHO_doux': 5, 'C_H_dans_L': 3, 'C_L_lineaire': 3, 'C_L_etoiles': 3,
    'Binning_x2': 1, 'Crop_reference': 1, 'Crop_appliquer': 1, 'H_dans_RGB_v2': 3, 'CombineHaWithRGB': 3, 'MAS': 4, 'MAS_light': 4, 'DarkStructureEnhance': 6, 'Agrandir_x2': 7,
    'Finition_LHE3': 6, 'SynthL': 1, 'SynthL_vers_L': 1, 'MAS_L': 4, 'Etoiles_NB_wainwright': 7,   # veille du 21 novembre 2026
}

NB = ('RSHO', 'SHO', 'HOO', 'RHOO')   # RHOO = RGB + HOO (étoiles RGB), demande de l'utilisateur du 4 décembre 2026
LUM = ('LRGB', 'LHA')   # workflows avec luminance : par défaut Statistical Stretch sur le RGB, GHS sur L
OPT = {'Fond_homogene', 'C_H_dans_L', 'Finition_LHE3', 'SynthL', 'SynthL_vers_L', 'MAS_L', 'Etoiles_NB_wainwright', 'GraXpert', 'Magenta_moins', 'Voile_PS', 'Temperature_PS_5', 'Temperature_PS_10', 'Turbo_palette', 'Gradient_auto_graxpert_rapide', 'Turbo_debut_graxpert', 'Turbo_fin', 'NBN_SHO_doux', 'C_Ha_RGB_rapide', 'Look_Lightroom', 'C_Stat_canaux_rapide', 'MAS_light', 'C_Lineaire_rapide', 'MAS_canaux', 'C_MAS_canaux_rapide', 'C_Palette_rapide', 'C_RGB_etoiles_rapide', 'Continuum_SHO', 'Copie_RGB_continuum', 'SXT_RGB_continuum', 'C_Continuum_prep', 'C_NB_renommer', 'C_Continuum_fin', 'NXT_H', 'NXT_O_S', 'Main_continuum', 'ImageSolver_seul', 'EZ_Soft_Stretch', 'Turbo_debut', 'H_dans_RGB', 'C_P3_rapide', 'Finition_saturee', 'Boost_finition_light', 'Boost_finition', 'WBPP', 'CC_auto', 'Find_Background', 'LinearFit_ref_H', 'H_dans_L', 'NBRGBCombination', 'HDRMT_30', 'HDRMT_40', 'HDRMT_50', 'HDRMT_eclat', 'Boost_final', 'Fond_desature', 'NXT_final', 'NXT_final_doux', 'NXT_final_fort', 'Fond_auto_clair', 'Nettoyage_sans_etoiles', 'Couleur_selective_SHO', 'Couleur_selective_SHO_2', 'Couleur_selective_SHO_3', 'ICC_sRGB', 'Export_Photoshop', 'Lecture_Photoshop', 'Fermer_tout', 'Gradient_auto_rapide', 'Boost_final_doux', 'SXT_non_lineaire', 'C_Fin_rapide', 'C_Etoiles_fond_rapide', 'Mode_rapide', 'C_Preparation_rapide', 'C_RGB_rapide', 'C_LRGB_rapide', 'C_L_rapide', 'STF', 'C_RGB_couleur_rapide', 'C_H_rapide', 'C_RGB_fin_rapide',
       'MT_etoiles', 'Halo_B_Gon', 'Etoiles_plafond', 'Saturation_grosses', 'SCNR_etoiles_violet', 'Etoiles_grosses', 'CorrectMagentaStars', 'SCNR_SHO', 'CloneStamp', 'Taches_fond', 'Perfect_Palette_Picker', 'NBColourMapper', 'H_en_luminance',
       'Etoiles_HOO_synth', 'DualBand_H', 'DualBand_O', 'SPFC_S',
       'Binning_x2', 'Crop_reference', 'Crop_appliquer', 'H_dans_RGB_v2', 'C_RGB_etire_rapide', 'DarkStructureEnhance', 'Agrandir_x2', 'Lineaire_rapide', 'Sharp_USM'}


def role(prefix, base):
    if prefix == 'RSHO' and base in ('C_L_etoiles', 'C_L_lineaire', 'Etoiles_L'):
        return 'opt'    # RGB + SHO : L pour les étoiles, en options (demande de l'utilisateur, 31 décembre 2026)
    if prefix in ('SHO', 'RSHO') and base in ('GHS_1_premier', 'GHS_3_fond'):
        return 'opt'    # SHO et RGB + SHO : GHS en option, Statistical_Stretch au chemin principal (demande de l'utilisateur, 20 octobre 2026)
    if prefix in NB and base == 'GHS_2_contraste':
        return 'opt'    # SHO, RGB + SHO et HOO : option entre GHS_1 et GHS_3 (14 novembre 2026 ; avant : chemin principal du 8 novembre)
    if prefix in NB and base in ('Fond_desature', 'Fond_auto'):
        return 'opt'    # narrowband : options P7 (demande de l'utilisateur, 14 novembre 2026)
    if prefix in ('SHO', 'RSHO') and base == 'Statistical_Stretch':
        return 'core'
    if prefix in NB and base in ('Voile_PS', 'Export_Photoshop', 'Lecture_Photoshop'):
        return 'core'   # chemin principal P7 en narrowband (demande de l'utilisateur, 12 novembre 2026)
    if prefix in LUM and base == 'Boost_final':
        return 'core'   # galaxies : chemin principal après Etoiles_screen (demande de l'utilisateur, 21 octobre 2026)
    if prefix in LUM and base == 'Star_Stretch':
        return 'opt'    # galaxies (demande de l'utilisateur) : option d'étirement des étoiles linéaires
    if (prefix in LUM or prefix in NB) and base in ('NXT_final', 'Fond_desature', 'HDRMT_30'):
        return 'core'   # narrowband aussi (demande de l'utilisateur, 8 octobre 2026)   # galaxies : finition en parties, NXT_final et Fond_desature dans le chemin principal (demande de l'utilisateur)
    if prefix in LUM and base == 'Statistical_Stretch':
        return 'opt'    # galaxies (demande de l'utilisateur, 5 octobre 2026) : MAS sur le RGB
    if prefix in ('SHO', 'HOO') and base in ('Star_Stretch', 'NB_to_RGB_Stars'):
        return 'opt'    # étirement fait par NB_to_RGB_Stars (Apply Star Stretch 5 / 1,0, demande de l'utilisateur, 8 octobre 2026)
    if prefix in ('SHO', 'HOO') and base == 'SCNR_etoiles_vert':
        return 'opt'    # SHO sans RGB : options étoiles sur NBtoRGB_stars (demande de l'utilisateur, 8 octobre 2026)
    if base in OPT or (base == 'MGC_MARS' and prefix in ('SHO', 'HOO')):   # RGB + SHO : MGC_MARS sur RGB au chemin principal (comme en LRGB)
        return 'opt'
    if base == 'Etoiles_screen':
        return 'et:screen'
    if base == 'Etoiles_reduites':
        return 'et:reduit'
    if base.startswith(('SPFC_', 'MGC_MARS')):
        return 'grad:mgc'
    if base == 'GradientCorrection':
        return 'grad:mgc|gc' if prefix in NB else 'grad:gc'   # en narrowband, S n'est pas dans MARS : GradientCorrection s'y ajoute
    if base == 'DBE':
        return 'grad:dbe'
    if base == 'GHS_3_fond':
        return 'core'   # assombrit le fond après GHS comme après Statistical Stretch
    if base.startswith('GHS_'):
        return 'str:ghs|mix' if prefix in LUM else 'str:ghs'
    if base == 'Statistical_Stretch':
        return 'str:stat|mix' if prefix in LUM else 'str:stat'
    if base in ('NBN_SHO', 'NBN_HOO', 'HOO_simple', 'SHO_simple'):
        return 'pal:nbn'
    if base in ('Foraxx_SHO', 'Foraxx_HOO'):
        return 'pal:foraxx'
    if base == 'HOO_Hubble':
        return 'pal:hubble'
    return 'core'


DEFAULT = {'grad': 'mgc', 'str': 'ghs', 'pal': 'nbn', 'et': 'reduit'}
WF_DEFAULT = {p: {'str': 'mix', 'et': 'screen'} for p in LUM}   # galaxies : pas de réduction d'étoiles par défaut
WF_DEFAULT.update({p: {'et': 'screen'} for p in NB})   # narrowband aussi : Etoiles_screen par défaut, Etoiles_reduites en alternative (demande de l'utilisateur, 8 octobre 2026)
WF_DEFAULT['RSHO'] = {'et': 'reduit'}   # RGB + SHO seul : Etoiles_reduites au chemin principal, Etoiles_screen en option (demande de l'utilisateur, 12 novembre 2026)
CHOICES = {
    'grad': ('Gradient', [('mgc', 'MGC + MARS (défaut)'), ('gc', 'GradientCorrection (sans MARS)'), ('dbe', 'DBE (nébuleuse qui remplit le champ)')]),
    'str': ('Étirement', [('mix', 'Statistical Stretch sur RGB + GHS sur L (défaut LRGB)'), ('ghs', 'GHS sur tout (défaut sans L)'), ('stat', 'Statistical Stretch sur tout (automatique ; jamais avec L : halos d\'étoiles)')]),
    'et': ('Étoiles', [('screen', 'Recombinaison simple (défaut galaxies)'), ('reduit', 'Recombinaison + réduction Blanshan (défaut nébuleuses)')]),
    'pal': ('Palette', [('nbn', 'NarrowbandNormalization (défaut)'), ('foraxx', 'Foraxx (or et bleu)'), ('hubble', 'Variante Hubble (HOO, tons dorés)')]),
}

# pour les options : quand les ajouter
WHEN = {
    # veille du 21 novembre 2026 (Ron Brecher, novembre 2026)
    'Finition_LHE3': "à la place de C_Finition, pour plus de relief à toutes les échelles : même courbe (saturation 0,58), puis LHE à 3 rayons (40, 150, 512) au lieu de 2 ; compare avec C_Finition sur la même image (Ctrl+Z entre les deux)",
    'SynthL': "L faible ou bruitée : super-L = L + R + G + B pondérées par leur rapport signal/bruit ; après LinearPatternSubtraction, avant Combinaison_RGB (R, G, B encore ouvertes) ; ensuite SynthL_vers_L",
    'SynthL_vers_L': "juste après SynthL : glisse sur L, qui prend les pixels de SyntheticLuminance (fermée ensuite) ; la suite du workflow ne change pas",
    'MAS_L': "à la place de GHS_1, GHS_2 et GHS_3_fond sur L sans étoiles linéaire : étirement automatique (comme le RGB) ; compare avec tes 3 GHS",
    'Look_Lightroom': "retouche finale façon Camera Raw / Lightroom (tes réglages : Exposition +0,25, Tons clairs -100, Blancs +50, Température +10) : glisse sur l'image SANS étoiles finie (après Fond_desature et Fond_auto), juste avant Etoiles_screen ; toute l'image par défaut (masque de luminance en option dans la fenêtre)",
    'C_Fin_rapide': "MODE RAPIDE, à la place de HDRMT_30, C_Finition, C_Sharp_MMT et NXT_final : sur l'image sans étoiles après LRGB_ajout_L (ou R_C_LRGB_rapide)",
    'C_Etoiles_fond_rapide': "MODE RAPIDE, à la place de Fond_desature, Fond_auto, Etoiles_L, Etoiles_screen, Boost_final, NXT_dernier et Export_TIFF : sur l'image sans étoiles finie, RGB_stars, L_stars et L ouvertes",
    'SXT_non_lineaire': "double-clic : ouvre StarXTerminator réglé pour une image ÉTIRÉE (Unscreen coché, Generate star image coché) ; à glisser sur une image non linéaire qui a encore des étoiles",
    'GraXpert': "à la place de GradientCorrection (ou de MGC + MARS) : extraction de fond par IA de GraXpert (IA seule, Sample-Free décoché, Subtraction, smoothing 0) sur chaque master linéaire ; module DeepSkyForge et application GraXpert 4.0.0 ou plus installés",
    'Gradient_auto_graxpert_rapide': "MODE RAPIDE, à la place de R_Gradient_auto_rapide (même place) : GraXpert au lieu de GradientCorrection, sur TOUTES les images ouvertes ; module et application GraXpert installés",
    'Turbo_palette': "MODE TURBO, à la place de R_C_Stat_canaux_rapide et R_C_Palette_rapide : canaux linéaires sans étoiles ouverts (après R_C_Lineaire_rapide ou T_Turbo_debut), double-clic puis Apply Global ; ensuite GLISSE R_C_Fin_rapide sur l'image créée",
    'Turbo_debut_graxpert': "MODE TURBO, comme T_Turbo_debut mais avec GraXpert au lieu de GradientCorrection : masters seuls ouverts, Conteneurs du workflow chargé, double-clic puis Apply Global (pas en glissant) ; module et application GraXpert installés",
    'Gradient_auto_rapide': "MODE RAPIDE, à la place de la phase 2 : GradientCorrection sur TOUTES les images ouvertes (plus d'ImageSolver : fait par Solver_auto en phase 1) ; à faire AVANT R_Lineaire_rapide (sans GradientCorrection)",
    'Mode_rapide': "repère du mode rapide (galaxies), sans effet : lis sa description pour l'ordre",
    'Continuum_auto': "avant CombineHaWithRGB, pour retirer le continuum de H (étoiles et cœur moins rougis) : double-clic puis Apply Global, fenêtre (Ha = H, Red (or RGB) = RGB), crée HaNB ; puis CombineHaWithRGB avec H Alpha = HaNB",
    'NXT_H': "ancien réglage par canal, à la place de NXT_NB : NXT 0,60 sur H sans étoiles après l'extraction",
    'NXT_O_S': "ancien réglage par canal : NXT 0,75 sur O et S sans étoiles après l'extraction, à la place de NXT_NB ou en plus si O ou S reste granuleux",
    'Main_continuum': "MODE RAPIDE, repère sans effet, après R_C_P3_rapide : E14_Continuum_auto se fait À LA MAIN (fenêtre), puis R_C_Ha_RGB_rapide",
    'C_Ha_RGB_rapide': "MODE RAPIDE, à la place de E15 à E17 : après E14_Continuum_auto (HaNB créée), GLISSE sur le RGB linéaire ; même calcul que CombineHaWithRGB en PixelMath natif (le script échoue dans un conteneur), NXT 0,80, puis H et HaNB fermées",
    'C_P3_rapide': "MODE RAPIDE, à la place de E10 à E13 : après R_Gradient_auto_rapide, GLISSE sur RGB (L et H ouvertes, Conteneurs-LHaRGB chargé) ; ensuite E14_Continuum_auto, R_C_Ha_RGB_rapide (ou E15 à E17)",
    'Star_Stretch': "étoiles étirées à part : SXT sur le RGB LINÉAIRE (Unscreen décoché, Generate star image coché) donne RGB_stars linéaire ; glisse Star_Stretch sur RGB_stars (Stretch Amount 6, SCNR) ; le RGB sans étoiles s'étire par MAS ; à la place de SXT_RGB_etire et SCNR_etoiles_vert",
    'EZ_Soft_Stretch': "à la place de MAS sur le RGB (ou des GHS sur L) : étirement automatique doux (HistogramTransformation, point noir et médiane calculés) ; puis SXT_RGB_etire et GHS_3_fond comme après MAS",
    'Turbo_fin': "MODE TURBO, à la place de R_C_RGB_etire_rapide, R_C_LRGB_rapide, R_C_Fin_rapide et R_C_Etoiles_fond_rapide (phases 4 à 7) : GLISSE sur le RGB LINÉAIRE avec étoiles, après les GHS sur L (L sans étoiles étirée ouverte) ; image finie et exportée",
    'Turbo_debut': "MODE TURBO, à la place de R_C_Preparation_rapide, R_Gradient_auto_rapide et R_Lineaire_rapide (phases 1 à 3) : masters seuls ouverts, double-clic puis Apply Global (pas en glissant) ; ensuite GHS_1_premier sur L",
    'C_Preparation_rapide': "MODE RAPIDE, à la place d'E00 à E03 : masters seuls ouverts, double-clic puis Apply Global (pas en glissant : ImageSolver échoue sur une image en cours de traitement) : Renommer_auto, LinearPatternSubtraction, Combinaison_RGB, Solver_auto (ImageSolver sur le RGB seulement) en un seul conteneur",
    'C_RGB_etire_rapide': "MODE RAPIDE, à la place de MAS, SXT_RGB_etire, SCNR_etoiles_vert, SCNR_RGB et GHS_3_fond sur le RGB (options SCNR_etoiles_violet et Saturation_grosses à passer à part si besoin) : glisse sur RGB linéaire avec étoiles ; MAS, SXT Unscreen (RGB_stars créée), SCNR vert sur RGB_stars, SCNR vert sur le RGB sans étoiles (SCNR_RGB), GHS fond (SP = HP = 0,12)",
    'Statistical_Stretch': "à la place de MAS sur le RGB avec étoiles (étirement statistique, étoiles plus grosses) ; puis SXT_RGB_etire",
    'Sharp_USM': "à la place de C_Sharp_MMT : accentuation finale par UnsharpMask, avant NXT_final, sur l'image sans étoiles ; masque de luminance appliqué par mélange PixelMath, fermé automatiquement",
    'Fond_auto': "après Fond_desature, sur l'image sans étoiles, avant Etoiles_screen : fond amené à 0,12 et neutre (grille 8 × 8)",
    'Lineaire_rapide': "MODE RAPIDE, à la place de la phase 3 du chemin principal : double-clic puis Apply Global ; lance les icônes du chemin principal sur RGB et L (LRGB : C_RGB_lineaire et C_L_lineaire ; LHaRGB : C_RGB_couleur, BXT_L_H sur L et H, NXT_L, SXT_L_lineaire) ; RGB linéaire avec étoiles, L linéaire sans étoiles, L_stars gardée pour Etoiles_L",
    'C_RGB_rapide': "MODE RAPIDE, à la place de C_RGB_lineaire, Statistical_Stretch et GHS_3_fond (sur RGB) : sur RGB après Gradient_auto_rapide ; BXT Correct Only, SPCC, BXT, NXT, Statistical Stretch sans dialogue, GHS fond ; étoiles gardées (SXT après LRGB)",
    'C_LRGB_rapide': "MODE RAPIDE, à la place de LRGB_ajout_L : glisse sur le RGB sans étoiles, L sans étoiles étirée ouverte ; LRGB_ajout_L (Saturation 0,5) seule",
    'C_L_rapide': "MODE RAPIDE, à la place de C_L_lineaire : sur L après Gradient_auto_rapide ; ensuite GHS_1_premier, GHS_2_contraste, GHS_3_fond sur L",
    'STF': "n'importe quand : double-clic pour ouvrir la fenêtre ScreenTransferFunction (bouton A = auto-étirement de l'affichage, Reset pour revenir), pixels inchangés",
    'C_RGB_couleur_rapide': "MODE RAPIDE LHaRGB, à la place de C_RGB_couleur : sur RGB ; GradientCorrection, BXT Correct Only, SPCC, BXT",
    'C_H_rapide': "MODE RAPIDE LHaRGB, à la place de BXT_L_H sur H : sur H ; GradientCorrection, BXT ; puis Continuum_auto et H_dans_RGB du chemin principal",
    'C_RGB_fin_rapide': "MODE RAPIDE LHaRGB, à la place de NXT_RGB, Statistical_Stretch et GHS_3_fond (sur RGB) : sur RGB après H_dans_RGB ; NXT, Statistical Stretch sans dialogue, GHS fond ; étoiles gardées (SXT après LRGB)",

    'LinearPatternSubtraction': "lignes horizontales résiduelles visibles sur un master (motif du capteur)",
    'WBPP': "seulement si tu repars des brutes (masters pas encore empilés)", 'CC_auto': "avec WBPP, si tu repars des brutes",
    'Find_Background': "champ rempli de nébuleuse : fond de référence pour SPCC",
    'LinearFit_ref_H': "fonds très différents entre H, O et S (conseillé avec Foraxx)", 
    'H_dans_L': "régions HII plus nettes (H injecté dans la luminance) ; HaNB avec résidus d'étoiles -> C_H_dans_L à la place",
    'C_H_dans_L': "régions HII plus nettes dans L, sans remettre d'étoiles : à la place de H_dans_L, après E16_C_RGB_bruit et avant E17_Fermer_continuum", 'NBRGBCombination': "alternative à la soustraction du continuum",
    'Finition_saturee': "à la place de C_Finition, couleurs trop ternes : même finition (masque, Courbes, LHE, LHE_fin, masque retiré) avec la saturation de l'ancienne version (0,65 au lieu de 0,58)",
    'Boost_finition_light': "un tout petit peu plus de couleur et de contraste après LHE_fin (version douce du Boost, rejouable)",
    'Boost_finition': "encore un peu plus de couleur et de contraste après LHE_fin (rejouable)",
    'Couleur_selective_SHO': "en P7, sur l'image sans étoiles revenue de Photoshop (tmp_PS) ou finie : ton profil Couleur sélective « SHO » de Photoshop (le plus fort : rouges et jaunes tirés vers l'or, verts -50/+50, cyans vers le bleu) ; un seul des trois profils",
    'Couleur_selective_SHO_2': "en P7, sur l'image sans étoiles revenue de Photoshop (tmp_PS) ou finie : ton profil « SHO_2 » (comme SHO, jaunes moitié moins tirés)",
    'Couleur_selective_SHO_3': "en P7, sur l'image sans étoiles revenue de Photoshop (tmp_PS) ou finie : ton profil « SHO_3 » (le plus doux : rouges inchangés, jaunes moitié moins)",
    'Magenta_moins': "zones magenta / violettes (R et B au-dessus de G) : sur l'image sans étoiles revenue de Photoshop (tmp_PS) ou finie, avant NXT_dernier et les étoiles ; retire le magenta du FOND du ciel seulement, sans toucher aux nébuleuses, aux bleus ni aux rouges",
    'Fond_homogene': "fond du ciel taché (luminosité ou couleur) sous un seuil, environ 0,10 : sur l'image étirée SANS étoiles, juste avant Fond_desature ; au-dessus du seuil (nébuleuse, galaxie) rien ne change",
    'Voile_PS': "tout à la fin, image finie, avant l'export : Correction du voile +20 façon Photoshop (fond un peu plus sombre, contraste et couleurs montés) ; modèle des brevets d'Adobe, calé sur une de tes images avant / après Photoshop",
    'Temperature_PS_5': "tout à la fin, image finie avec étoiles, avant l'export : Température +5 de Photoshop (Couleur et vibrance), reproduite d'après une mesure ; image plus chaude",
    'Temperature_PS_10': "tout à la fin, image finie avec étoiles, avant l'export : Température +10 de Photoshop, reproduite d'après une mesure ; à la place de Temperature_PS_5",
    'Contraste_GHS': "tout à la fin, sur l'image finie avec étoiles, avant Export_TIFF : un peu plus de contraste sans toucher au fond",
    'ICC_sRGB': "tout à la fin, avant une finition dans Photoshop, Lightroom ou Affinity : image convertie en sRGB IEC61966-2.1 (couleurs identiques dans l'autre logiciel)",
    'Export_TIFF': "tout à la fin : copie enregistrée en TIFF 16 bits sRGB, profil ICC intégré, pour Photoshop, Lightroom ou Affinity",
    'Export_Photoshop': "pour retoucher dans Photoshop : TIFF 16 bits sRGB enregistré sous tmp.tiff (dossier temporaire), puis ouvert dans Photoshop ; Export_TIFF reste l'export final au nom de l'objet",
    'Lecture_Photoshop': "après tes retouches dans Photoshop (Ctrl+S sur tmp.tiff) : rouvre tmp.tiff dans PixInsight, nouvelle vue tmp_PS",
    'Fermer_tout': "tout à la fin, après Export_TIFF : ferme toutes les vues ouvertes sans demander (image suivante)",
    'Nettoyage_sans_etoiles': "avant la partie 1, sur l'image sans étoiles juste après LRGB (RGB_stars ouverte) : taches rondes floues ou halo coloré laissés par SXT autour des étoiles",
    'NXT_final_doux': "partie 3, à la place de NXT_final : données très propres, ou aspect plastique avec 0,40 (Denoise 0,25)",
    'NXT_final_fort': "partie 3, à la place de NXT_final : bruit encore visible dans le fond (Denoise 0,60)",
    'Fond_auto_clair': "à la place de Fond_auto : image trop sombre, fond amené à 0,14, après Fond_desature, avant Etoiles_screen",
    'HDRMT_30': "cœur un peu trop clair, mais HDRMT_40 aplatit trop (HDRMT appliqué à 30 %, effet plus léger)",
    'HDRMT_40': "partie 1, à la place de HDRMT_30 : cœur encore trop clair (HDRMT appliqué à 40 %)",
    'HDRMT_50': "cœur de galaxie ou nébuleuse brillante brûlé (HDRMT appliqué à 50 %)",
    'Fond_desature': "fond du ciel teinté (violet, bruit de couleur) sur l'image finie : couleur retirée du fond seulement",
    'Boost_final_doux': "À LA PLACE de Boost_final (chemin principal), moitié moins fort (courbes c et S montées de moitié) : un petit cran de couleur sur l'image finie, sans toucher aux étoiles ; L encore ouverte",
    'Boost_final': "sur l'image FINIE, étoiles comprises : un peu plus de couleur sur les zones claires (masque de luminance simple tiré de l'image, courbes chrominance et saturation)",
    'HDRMT_eclat': "cœur laiteux sans détail, mais terne avec HDRMT seul : HDRMT à 40 % puis Boost_finition_light, en un glisser", 'NXT_final': "bruit visible sur l'image finale",
    'SCNR_etoiles_violet': "étoiles violettes (R et B nettement au-dessus de G à la sonde, surtout en LHaRGB) : après SCNR_etoiles_vert, glisse sur n'importe quelle image (traite RGB_stars) ; Invert, SCNR vert 1,0, Invert ; pas dans le rapide",
    'Saturation_grosses': "grosses étoiles presque blanches, petites assez colorées : glisse sur n'importe quelle image (traite RGB_stars) après SCNR_etoiles_vert ; seules les grosses étoiles et leur halo sont saturés ; pas dans le rapide (à la main après R_C_RGB_etire_rapide si besoin)",
    'Etoiles_grosses': "grosses étoiles trop présentes, mais Etoiles_reduites réduirait toutes les étoiles : glisse sur l'image d'étoiles (RGB_stars) AVANT Etoiles_screen ; en rapide, avant R_C_Etoiles_fond_rapide",
    'Etoiles_plafond': "cœurs d'étoiles cramés à 1 (blanc pur) : glisse sur l'image d'étoiles (RGB_stars) AVANT Etoiles_screen ; en rapide, avant R_C_Etoiles_fond_rapide",
    'MT_etoiles': "réduction d'étoiles supplémentaire", 'Halo_B_Gon': "halos autour des étoiles brillantes ; attention, réduit aussi les petites étoiles (pour les grosses seulement : Etoiles_grosses)",
    'CorrectMagentaStars': "étoiles magenta", 'SCNR_SHO': "reste de vert après la palette",
    'Taches_fond': "fond marbré de taches de couleur (rouges, bleues) qui restent après GraXpert ou GradientCorrection : sur le RGB étiré SANS étoiles, après SCNR_RGB, avant LRGB ; la luminosité ne change pas (elle vient de L)",
    'CloneStamp': "défaut local sur une image étirée SANS étoiles (reste d'étoile, trace de satellite, poussière, pixel chaud) : à la main, sur L après les GHS ou sur le RGB après SXT_RGB_etire, avant LRGB ; pas dans le rapide",
    'SCNR_RGB': "dominante verte sur la galaxie ou le fond (sonde : G au-dessus de R et B) : SCNR vert sur le RGB SANS étoiles, après SXT_RGB_etire, avant GHS_3_fond et LRGB ; aussi dans R_C_RGB_etire_rapide",
    'Perfect_Palette_Picker': "comparer 16 palettes avant de choisir", 'NBColourMapper': "teintes libres, filtre par filtre",
    'H_en_luminance': "détail plus net en HOO (H en luminance)", 'Etoiles_HOO_synth': "alternative à NB to RGB pour les étoiles",
    'DualBand_H': "caméra couleur avec filtre dual-band", 'DualBand_O': "caméra couleur avec filtre dual-band",
    'SPFC_S': "seulement si ta base MARS couvre S (pas le cas de DR2)",
    'ImageSolver_seul': "secours : ImageSolver seul, si l'icône ImageSolver (date + ImageSolver) s'arrête après la date",
    'Etoiles_reduites': "à la place d'Etoiles_screen, si les étoiles sont trop présentes (recombinaison + réduction Blanshan)",
    # icônes à tester (demande de l'utilisateur, 5 octobre 2026)
    'Crop_reference': "bandes noires sur les bords (masters décalés) : étape 1 du crop commun, après Renommer_auto, avant Combinaison_RGB ; image Crop_ref (minimum de toutes les images) et DynamicCrop ouvert",
    'Crop_appliquer': "étape 2 du crop commun, après le cadre tracé et appliqué sur Crop_ref : même crop sur toutes les images ouvertes",
    'MAS_light': "étirement plus doux que MAS (Aggressiveness 0,15 au lieu de 0,70, saturation 0,50 au lieu de 0,75) : à la place de MAS, sur le RGB LINÉAIRE avec ses étoiles, quand MAS rend l'image trop claire ou trop saturée ; ensuite SXT_RGB_etire comme après MAS",
    'Binning_x2': "traitement 4 fois plus rapide et moins de bruit (0,528″/px au lieu de 0,264″/px, l'image du CDK17 est suréchantillonnée) : double-clic puis Apply Global juste après Solver_auto, toutes les images divisées par 2 ; pour un grand tirage, Agrandir_x2 avant l'export",
    'H_dans_RGB_v2': "TEST, à la place de CombineHaWithRGB ou H_dans_RGB : HaNB injecté sans son fond (HaNB − med(HaNB)) dans R, et 20 % dans B (Hβ) : régions HII plus roses, fond inchangé",
    'H_dans_RGB': "à la place de CombineHaWithRGB : injection simple R + w·HaNB (PixelMath), sur le RGB linéaire après Continuum_auto",
    'MAS': "TEST, à la place des GHS ou de Statistical Stretch : MultiscaleAdaptiveStretch avec tes réglages (fond 0,15, saturation) ; glisse sur l'image LINÉAIRE",
    'DarkStructureEnhance': "TEST, avant C_Finition : bandes de poussière et structures sombres plus marquées (script livré avec PixInsight)",
    'Agrandir_x2': "après Binning_x2, pour un grand tirage : image agrandie 2 fois (Lanczos 3) juste avant Export_TIFF ; ne recrée pas le détail perdu",
    'MGC_MARS': "image RGB (étoiles du workflow RGB + SHO) ou master L",
}


def is_default(r, prefix=None):
    if r == 'core':
        return True
    if r == 'opt':
        return False
    g, vals = r.split(':')
    return WF_DEFAULT.get(prefix, {}).get(g, DEFAULT[g]) in vals.split('|')

# Conteneurs (ProcessContainer) : suites d'étapes sans réglage intermédiaire, appliquées à la même image.
# nom -> (image cible, étapes). Un conteneur n'est utilisé que si toutes ses étapes sont dans la sélection.
_FIN = ('C_Finition', "l'image sans étoiles étirée (masque_L créé, Courbes, LHE et LHE_fin, mélange par masque_L, copie et masque fermés automatiquement)", ['Masque_L', 'Courbes', 'LHE', 'LHE_fin', 'Masque_retirer'])
# galaxies : Courbes à saturation 0,58 (demande de l'utilisateur : l'ancienne, 0,65, saturait trop ; elle reste en option Finition_saturee)
_FIN_G = ('C_Finition', "l'image sans étoiles étirée (masque_L créé, Courbes, LHE et LHE_fin sur une copie, mélange par masque_L, copie et masque fermés automatiquement) ; courbe en S, saturation 0,5 -> 0,58 (couleurs trop ternes : Finition_saturee, 0,65, à la place)", _FIN[2])
CONTAINERS = {
    # LRGB (demande de l'utilisateur, 5 octobre 2026) : L sans étoiles (C_L_lineaire finit par SXT), RGB étiré par MAS avec étoiles puis SXT ; fond final = Fond_desature seul
    'LRGB': [('C_RGB_lineaire', "l'image RGB combinée, linéaire, gradient retiré (étoiles gardées) : BXT Correct Only, SPCC, BXT, NXT", ['BXT_CorrectOnly', 'SPCC', 'BXT_RGB', 'NXT_RGB']),
             ('C_L_lineaire', "le master L, linéaire, gradient retiré : BXT, NXT, puis SXT (L sans étoiles ; L_stars gardée pour Etoiles_L en phase 7)", ['BXT_L', 'NXT_L', 'SXT_L_lineaire']),
             _FIN_G],
    'LHA': [('C_RGB_couleur', "l'image RGB combinée, linéaire, gradient retiré", ['BXT_CorrectOnly', 'SPCC', 'BXT_RGB']),
            ('C_RGB_bruit', "l'image RGB après CombineHaWithRGB (ou H_dans_RGB ; et H_dans_L éventuel) : NXT ; ensuite Fermer_continuum (icône à part, demande de l'utilisateur)", ['NXT_RGB']),
            _FIN_G],   # LHaRGB (demande de l'utilisateur) : étoiles gardées jusqu'à LRGB, plus de C_RGB_etoiles_bruit ni de C_L_lineaire (NXT seul)
    'RSHO': [('C_SHO_lineaire', "l'image SHO combinée, linéaire : BXT, SXT (étoiles à part), puis NXT sur l'image sans étoiles", ['BXT_NB', 'SXT_lineaire', 'NXT_NB']),
             ('C_Extraction_SHO', "l'image SHO sans étoiles", ['Extraire_S', 'Extraire_H', 'Extraire_O']),
             ('C_RGB_lineaire', "l'image RGB combinée, linéaire, gradient retiré (étoiles gardées) : BXT Correct Only, SPCC, BXT, NXT", ['BXT_CorrectOnly', 'SPCC', 'BXT_RGB', 'NXT_RGB']), _FIN_G],
    'SHO': [('C_SHO_lineaire', "l'image SHO combinée, linéaire : BXT, SXT (étoiles à part), puis NXT sur l'image sans étoiles", ['BXT_NB', 'SXT_lineaire', 'NXT_NB']),
            ('C_Extraction_SHO', "l'image SHO sans étoiles", ['Extraire_S', 'Extraire_H', 'Extraire_O']),
            ('C_Extraction_etoiles', "l'image d'étoiles SHO, linéaire", ['Extraire_S_stars', 'Extraire_H_stars', 'Extraire_O_stars']), _FIN_G],
    'HOO': [('C_HOO_lineaire', "l'image HOO combinée, linéaire : BXT, SXT (étoiles à part), puis NXT sur l'image sans étoiles", ['BXT_NB', 'SXT_lineaire', 'NXT_NB']),
            ('C_Extraction_HOO', "l'image HOO sans étoiles", ['Extraire_H', 'Extraire_O']),
            ('C_Extraction_etoiles', "l'image d'étoiles HOO, linéaire", ['Extraire_H_stars', 'Extraire_O_stars']), _FIN_G],
    'RHOO': [('C_HOO_lineaire', "l'image HOO combinée, linéaire : BXT, SXT (étoiles à part, non utilisées), puis NXT sur l'image sans étoiles", ['BXT_NB', 'SXT_lineaire', 'NXT_NB']),
             ('C_Extraction_HOO', "l'image HOO sans étoiles", ['Extraire_H', 'Extraire_O']),
             ('C_RGB_lineaire', "l'image RGB combinée, linéaire, gradient retiré (étoiles gardées) : BXT Correct Only, SPCC, BXT, NXT", ['BXT_CorrectOnly', 'SPCC', 'BXT_RGB', 'NXT_RGB']), _FIN_G],
}


# Textes d'option propres au narrowband
WHEN_NB = {
    'Finition_LHE3': "à la place de C_Finition, pour plus de relief à toutes les échelles : même courbe (saturation 0,58), puis LHE à 3 rayons (40, 150, 512) au lieu de 2 ; compare avec C_Finition sur la même image (Ctrl+Z entre les deux)",
    'Etoiles_NB_wainwright': "à la place d'Etoiles_NB_auto (même place, mêmes étoiles linéaires) : autre mélange de couleur des étoiles (Steve Wainwright) ; compare les deux NBtoRGB_stars",
    'NBN_SHO_doux': "à la place de NBN_SHO, à tester : réglages plus doux (Deep Space Place 2026 : Lightness Off, SCNR 0,20, OIII 1,2, SII 1,4) ; glisse sur SHO_etire après SHO_simple, compare avec NBN_SHO",
    'C_Stat_canaux_rapide': "MODE RAPIDE, à la place de GHS_1 et GHS_2 sur les canaux (Statistical Stretch, médiane 0,25) : S, H, O linéaires sans étoiles ouverts (après R_C_Lineaire_rapide ou T_Turbo_debut), double-clic puis Apply Global (pas en glissant) ; ensuite la palette (GHS_2_contraste et GHS_3_fond en option)",
    'NB_to_RGB_Stars': "à la place d'Etoiles_NB_auto, à la main dans la fenêtre du script SetiAstro (même mélange) ; LinearFit des étoiles sur H_stars avant",
    'Star_Stretch': "seulement si NB_to_RGB_Stars a été lancé sans Apply Star Stretch (ou pour HOO_stars, Stars_HOO) : sur l'image d'étoiles LINÉAIRE",
    'SCNR_etoiles_vert': "étoiles vertes : sur NBtoRGB_stars étirée (SHO sans RGB) ou RGB_stars, avant Etoiles_screen ; glisse sur n'importe quelle image",
    'SCNR_etoiles_violet': "étoiles violettes (R et B nettement au-dessus de G à la sonde) : après SCNR_etoiles_vert, glisse sur n'importe quelle image ; Invert, SCNR vert 1,0, Invert ; pas dans le rapide",
    'Saturation_grosses': "grosses étoiles presque blanches, petites assez colorées : glisse sur n'importe quelle image après les SCNR ; seules les grosses étoiles et leur halo sont saturés ; pas dans le rapide",
    'Boost_final': "un peu plus de couleur sur les zones brillantes : sur l'image SANS étoiles finie, avant Fond_desature et Etoiles_screen (masque de luminance simple tiré de l'image)",
    'Boost_final_doux': "comme Boost_final mais moitié moins fort : un petit cran de couleur, sur l'image SANS étoiles, avant Fond_desature et Etoiles_screen",
    'MAS_light': "étirement plus doux que MAS (Aggressiveness 0,15, saturation 0,50) : à la place de MAS sur le RGB (RGB + SHO, fin de phase 3), ou de MAS_canaux / des GHS sur chaque canal sans étoiles ; glisse sur l'image linéaire",
    'C_Fin_rapide': "MODE RAPIDE, à la place de HDRMT_30, C_Finition, C_Sharp_MMT et NXT_final : GLISSE sur l'image sans étoiles après la palette (SHO_etire après NBN_SHO, ou l'image de ta palette)",
    'C_Etoiles_fond_rapide': "MODE RAPIDE, à la place de Fond_desature, Fond_auto, Etoiles_screen, NXT_dernier et Export_TIFF : GLISSE sur l'image sans étoiles finie, image d'étoiles du workflow ouverte et étirée",
    'MAS_canaux': "à la place de GHS_1 et GHS_2 : MultiscaleAdaptiveStretch sur chaque canal sans étoiles, même fond cible 0,25 pour tous (règle du même fond), puis GHS_3_fond sur chaque canal ; glisse sur S, puis H, puis O (ou R_C_MAS_canaux_rapide) ; non testé en narrowband",
    'C_MAS_canaux_rapide': "MODE RAPIDE, à la place de GHS_1 et GHS_2 sur les canaux (MAS fond 0,25) : S, H, O (HOO : H, O) linéaires sans étoiles ouverts (après R_C_Lineaire_rapide ou T_Turbo_debut), double-clic puis Apply Global (pas en glissant) ; ensuite GHS_3_fond sur chaque canal, puis la palette",
    'C_Palette_rapide': "MODE RAPIDE, à la place de SHO_simple et NBN_SHO : S, H, O étirés (après les GHS, même fond), double-clic puis Apply Global (pas en glissant) ; ensuite la finition sur SHO_etire",
    'C_RGB_etoiles_rapide': "MODE RAPIDE, à la place de MAS, SXT_RGB_etire, SCNR_etoiles_vert et Fermer_RGB : RGB linéaire avec étoiles ouvert (après C_RGB_lineaire, R_C_Lineaire_rapide ou T_Turbo_debut), double-clic puis Apply Global (pas en glissant) ; options SCNR_etoiles_violet et Saturation_grosses ensuite, sur RGB_stars, à la main si besoin",
    'Turbo_debut': "MODE TURBO, à la place de R_C_Preparation_rapide, R_Gradient_auto_rapide et R_C_Lineaire_rapide (phases 1 à 3 ; RGB + SHO : aussi R_C_RGB_etoiles_rapide) : masters seuls ouverts, Conteneurs du workflow chargé, double-clic puis Apply Global (pas en glissant) ; ensuite GHS_1_premier sur H",
    'C_Continuum_prep': "continuum retiré de H, O, S (lumière d'étoiles et de poussière hors des canaux) ; pas sur une nébuleuse en émission brillante (cœur noirci : son émission est aussi dans R et G) : étape 1 de 3, fin de phase 3 (après C_Extraction_SHO et C_RGB_lineaire, ou après R_C_Lineaire_rapide ; AVANT MAS, qui étire le RGB) ; double-clic puis Apply Global : copie RGB_cont du RGB, sans étoiles (RGB garde les siennes pour MAS)",
    'Continuum_SHO': "étape 2 de 3, après C_Continuum_prep : double-clic puis Apply Global, fenêtre : Ha = H, OIII = O, SII = S, Red (or RGB) = RGB_cont, Green = Select Image, Starless coché ; crée HaNB, OIIINB, SIINB",
    'C_Continuum_fin': "étape 3 de 3, après Continuum_SHO : double-clic puis Apply Global ; ferme S, H, O, RGB_cont, puis HaNB, OIIINB, SIINB deviennent H, O, S ; ensuite GHS_1_premier sur H",
    'Copie_RGB_continuum': "lancée par C_Continuum_prep (ne pas utiliser seule) : copie RGB_cont du RGB linéaire",
    'SXT_RGB_continuum': "lancée par C_Continuum_prep (ne pas utiliser seule) : étoiles retirées de RGB_cont, sans image d'étoiles",
    'C_NB_renommer': "lancé par C_Continuum_fin (ne pas utiliser seul) : HaNB, OIIINB, SIINB recopiées en H, O, S",
    'C_Lineaire_rapide': "MODE RAPIDE, à la place de toute la phase 3 (combinaison, conteneur linéaire, extraction) : après R_Gradient_auto_rapide, double-clic puis Apply Global (pas en glissant) ; Conteneurs du workflow chargé ; ensuite GHS_1_premier sur H",
    'Gradient_auto_rapide': "MODE RAPIDE, à la place de toute la phase 2 (ImageSolver, SPFC, MGC + MARS, GradientCorrection) : GradientCorrection sur TOUTES les images ouvertes, après R_C_Preparation_rapide (astrométrie déjà faite) ; ensuite la phase 3 du chemin principal (Combinaison)",
    'C_Preparation_rapide': "MODE RAPIDE, à la place de LinearPatternSubtraction, Renommer_auto (Combinaison_RGB en RGB + SHO) et Solver_auto : masters seuls ouverts, double-clic puis Apply Global (pas en glissant : ImageSolver échoue sur une image en cours de traitement) ; ImageSolver sur le RGB seulement ; ensuite R_Gradient_auto_rapide (ou la phase 2 avec ImageSolver sur S, H, O : SPFC en a besoin)",
    'Binning_x2': "traitement 4 fois plus rapide et moins de bruit (0,528″/px au lieu de 0,264″/px, l'image du CDK17 est suréchantillonnée ; FWHM sous le plafond de 8 px de BXT) : double-clic puis Apply Global juste après Solver_auto (phase 1) ou R_C_Preparation_rapide, toutes les images divisées par 2 ; pour un grand tirage, Agrandir_x2 avant l'export",
    'EZ_Soft_Stretch': "à la place des GHS : étirement automatique doux de chaque canal sans étoiles (HistogramTransformation, point noir et médiane calculés) ; même médiane cible pour tous les canaux",
    'Nettoyage_sans_etoiles': "avant la partie 1, sur l'image sans étoiles après la palette (image d'étoiles ouverte) : taches rondes floues ou halo coloré laissés par SXT autour des étoiles",
    'Fond_auto_clair': "à la place de Fond_auto : image trop sombre, fond amené à 0,14, après Fond_desature, avant la recombinaison des étoiles",
}

# texte d'option propre à un workflow (prioritaire)
WHEN_PREFIX = {('SHO', 'MAS_canaux'): WHEN_NB['MAS_canaux'].replace(" (ou R_C_MAS_canaux_rapide)", "")}   # pas de rapide P4 en SHO sans RGB (20 octobre 2026)

# SHO et RGB + SHO : Statistical_Stretch au chemin principal, GHS en option (demande de l'utilisateur, 20 octobre 2026)
_STAT_SUBS = [("ensuite GHS_1_premier sur H", "ensuite Statistical_Stretch sur S, H et O"),
              ("ensuite GHS_3_fond sur chaque canal", "ensuite GHS_2_contraste ; GHS_3_fond (option) seulement si le fond est trop clair"),
              ("puis GHS_3_fond sur chaque canal", "puis GHS_2_contraste ; GHS_3_fond (option) seulement si le fond est trop clair"),
              ("à la place de GHS_1 et GHS_2", "à la place de Statistical_Stretch"), ("après les GHS", "après Statistical_Stretch"),
              ("à la place des GHS", "à la place de Statistical_Stretch"), ("des GHS sur chaque canal", "de Statistical_Stretch sur chaque canal")]
for _p in ('SHO', 'RSHO'):
    for _b, _t in WHEN_NB.items():
        _t = WHEN_PREFIX.get((_p, _b), _t)
        _n = _t
        for _a, _c in _STAT_SUBS:
            _n = _n.replace(_a, _c)
        if _n != _t:
            WHEN_PREFIX[(_p, _b)] = _n
    WHEN_PREFIX[(_p, 'GHS_1_premier')] = "à la place de Statistical_Stretch : étirement à la main de chaque canal sans étoiles, H d'abord, puis O et S jusqu'au même fond ; ensuite GHS_2_contraste et GHS_3_fond"
    WHEN_PREFIX[(_p, 'GHS_2_contraste')] = "plus de contraste : après Statistical_Stretch (ou GHS_1_premier), sur chaque canal, même réglage pour les trois, avant la palette"
    WHEN_PREFIX[(_p, 'GHS_3_fond')] = "fond trop clair après Statistical_Stretch (0,25) ou les GHS : sur chaque canal, même SP = HP pour tous (0,22 après Statistical Stretch), fond vers 0,12–0,14, avant la palette"
WHEN_PREFIX[('HOO', 'GHS_2_contraste')] = "plus de contraste : après GHS_1_premier, sur H puis O, même réglage pour les deux, avant GHS_3_fond"   # option (demande de l'utilisateur, 22 octobre 2026)
WHEN_PREFIX[('RSHO', 'Etoiles_screen')] = "à la place d'Etoiles_reduites (chemin principal en RGB + SHO), si tu ne veux pas réduire les étoiles : recombinaison simple"   # 12 novembre 2026
for _p in ('SHO', 'RSHO', 'HOO'):   # options P7 en narrowband (14 novembre 2026)
    WHEN_PREFIX[(_p, 'Fond_desature')] = "teinte ou violet sur le fond du ciel : sur l'image sans étoiles, avant les étoiles ; dégradé autour de la nébuleuse"
    WHEN_PREFIX[(_p, 'Fond_auto')] = "fond trop clair ou teinté (vrai fond de ciel visible) : sur l'image sans étoiles, avant les étoiles ; nébuleuse qui remplit le champ : à sauter"
for _p in ('SHO', 'RSHO'):
    WHEN_PREFIX[(_p, 'SCNR_SHO')] = "reste de vert sur l'image finie (P7) : sur l'image sans étoiles revenue de Photoshop (tmp_PS) ou finie, avant les étoiles"
for _p in ('SHO', 'RSHO', 'HOO'):   # turbos du début jusqu'à la palette (14 novembre 2026)
    WHEN_PREFIX[(_p, 'Turbo_debut')] = "MODE TURBO, phases 1 à 5 en un clic (préparation, gradient, phase linéaire, Statistical Stretch, palette) : masters seuls ouverts, Conteneurs du workflow chargé, double-clic puis Apply Global ; ensuite GLISSE R_C_Fin_rapide (P6) sur l'image créée"
    WHEN_PREFIX[(_p, 'Turbo_debut_graxpert')] = "comme T_Turbo_debut (phases 1 à 5) mais avec GraXpert au lieu de GradientCorrection : Lune ou gradient qui résiste ; risque d'enlever des voiles faibles"

# RGB + SHO avec un master L (31 décembre 2026)
WHEN_PREFIX[('RSHO', 'C_L_etoiles')] = "tu as un master L : ses étoiles, plus nettes, serviront aux étoiles RGB ; étape 1 de 2, en phase 3 ; ensuite Etoiles_L en phase 7"
WHEN_PREFIX[('RSHO', 'C_L_lineaire')] = "lancée par C_L_etoiles (ne pas utiliser seule) : BXT, NXT et SXT sur L"
WHEN_PREFIX[('RSHO', 'Etoiles_L')] = "tu as un master L : étoiles RGB plus nettes ; étape 2 de 2, après C_L_etoiles (phase 3), juste avant Etoiles_reduites (ou Etoiles_screen)"

# RGB + HOO (4 décembre 2026) : textes du HOO
for (_p, _b), _t in list(WHEN_PREFIX.items()):
    if _p == 'HOO' and ('RHOO', _b) not in WHEN_PREFIX:
        WHEN_PREFIX[('RHOO', _b)] = _t
WHEN_PREFIX[('RHOO', 'Turbo_debut')] = WHEN_PREFIX[('HOO', 'Turbo_debut')].replace("(préparation, gradient, phase linéaire,", "(préparation, gradient, phase linéaire, étoiles RGB_stars,")
for _b in ('C_Preparation_rapide', 'MAS_light', 'C_Fin_rapide'):
    WHEN_PREFIX[('RHOO', _b)] = WHEN_NB[_b].replace("en RGB + SHO", "en RGB + HOO").replace("(RGB + SHO, fin de phase 3)", "(fin de phase 3)").replace("(SHO_etire après NBN_SHO, ou l'image de ta palette)", "(HOO_etire après NBN_HOO, ou l'image de ta palette)")
WHEN_PREFIX[('RHOO', 'SCNR_etoiles_vert')] = "étoiles vertes : sur RGB_stars, avant Etoiles_screen ; glisse sur n'importe quelle image"

def when(prefix, base):
    if (prefix, base) in WHEN_PREFIX:
        return WHEN_PREFIX[(prefix, base)]
    return WHEN_NB[base] if prefix in NB and base in WHEN_NB else WHEN[base]
