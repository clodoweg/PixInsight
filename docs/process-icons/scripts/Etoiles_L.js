// ----------------------------------------------------------------------------
// Etoiles_L.js — donne aux étoiles RGB (RGB_stars) la netteté des étoiles de L.
// ----------------------------------------------------------------------------
// Galaxies (LRGB, LHaRGB ; demande de l'utilisateur, 3 décembre 2026 :
// étoiles un peu floues, elles venaient du RGB seul). Icône E##_Etoiles_L,
// phase 7, juste avant Etoiles_screen. Il faut :
//   - L_stars : étoiles de L, LINÉAIRES, créées par SXT_L_lineaire (phase 3) ;
//   - RGB_stars : étoiles du RGB, déjà étirées (MAS puis SXT_RGB_etire).
// Étapes :
//   1. L_stars est étirée avec la courbe de Star Stretch
//      y = 3^a·x / ((3^a − 1)·x + 1) ; a automatique (auto = true) : choisi
//      pour que la luminosité moyenne de L_stars étirée égale celle de
//      RGB_stars (luminance Rec. 709), sinon a = amount ;
//   2. luminance mélangée : partL × L_stars étirée + (1 − partL) × luminance
//      de RGB_stars (partL 0,5 : L apporte la finesse, la moitié RGB limite
//      le blanchiment des cœurs et les anneaux si les tailles diffèrent) ;
//   3. LRGBCombination applique cette luminance à RGB_stars (couleur gardée),
//      sur une copie puis recopie (un Ctrl+Z) ;
//   4. image de travail fermée ; L_stars fermée si fermerL = true.
// L_stars absente : avertissement, RGB_stars inchangée (le workflow continue).
// Contrôle à 1:1 : anneau blanc ou coloré autour des étoiles -> partL 0,3 ;
// cœurs blanchis -> partL plus bas ou saturation 0,40.
//
// Installation (Mac et PC) : dans src/scripts/clodoweg de PixInsight.
// ----------------------------------------------------------------------------

#feature-id    Etoiles_L : clodoweg > Étoiles RGB avec la netteté de L
#feature-info  Étire L_stars au niveau de RGB_stars et l'applique en \
   luminance (mélangée) aux étoiles RGB_stars.

#include "clodoweg_ui.jsh"

#define EL_TITLE "Etoiles L"

function elParams()
{
   return { etoilesL: cwParam( "etoilesL", "L_stars" ), etoilesRGB: cwParam( "etoilesRGB", "RGB_stars" ),
            auto: cwBool( "auto", true ), amount: parseFloat( cwParam( "amount", "6" ) ),
            partL: parseFloat( cwParam( "partL", "0.5" ) ), saturation: parseFloat( cwParam( "saturation", "0.5" ) ),
            fermerL: cwBool( "fermerL", true ) };
}

function elExport( p )
{
   Parameters.set( "etoilesL", p.etoilesL );
   Parameters.set( "etoilesRGB", p.etoilesRGB );
   Parameters.set( "auto", p.auto ? "true" : "false" );
   Parameters.set( "amount", p.amount.toFixed( 1 ) );
   Parameters.set( "partL", p.partL.toFixed( 2 ) );
   Parameters.set( "saturation", p.saturation.toFixed( 2 ) );
   Parameters.set( "fermerL", p.fermerL ? "true" : "false" );
}

function elDialog( p )
{
   let d = new CWDialog( EL_TITLE, "<b>Étoiles L</b> : donne aux étoiles RGB (RGB_stars) la netteté des étoiles de L (L_stars, linéaires, créées par SXT_L_lineaire). " +
                         "L_stars est étirée au niveau de RGB_stars, puis sa luminance est mélangée à celle des étoiles RGB ; la couleur reste celle du RGB. " +
                         "À lancer juste avant Etoiles_screen. Ctrl+Z sur RGB_stars pour revenir aux étoiles RGB seules.", "Saturation (LRGB) :" );
   d.viewList( "Étoiles de L :", cwViewById( p.etoilesL ), "L_stars : étoiles de L, linéaires (SXT_L_lineaire).", function( v ) { p.etoilesL = v.isNull ? "" : v.id; } );
   d.viewList( "Étoiles RGB :", cwViewById( p.etoilesRGB ), "RGB_stars : étoiles du RGB, étirées (SXT_RGB_etire).", function( v ) { p.etoilesRGB = v.isNull ? "" : v.id; } );
   d.check( "Étirement automatique de L_stars", p.auto, "Coché : étirement choisi pour que L_stars ait la même luminosité moyenne que RGB_stars.", function( c ) { p.auto = c; } );
   d.numeric( "Étirement (amount) :", 0, 12, 1, p.amount, "Utilisé si l'étirement automatique est décoché : 6 = Star Stretch ; plus haut = étoiles de L plus grosses et plus claires.", function( v ) { p.amount = v; } );
   d.numeric( "Part de L :", 0, 1, 2, p.partL, "0,5 par défaut ; plus haut = plus net ; anneaux ou cœurs blanchis -> 0,3 ; 0 = étoiles RGB seules.", function( v ) { p.partL = v; } );
   d.numeric( "Saturation (LRGB) :", 0, 1, 2, p.saturation, "Saturation de LRGBCombination : 0,5 neutre ; plus bas = plus saturé (0,40 si les étoiles pâlissent).", function( v ) { p.saturation = v; } );
   d.check( "Fermer L_stars après", p.fermerL, "Ferme l'image des étoiles de L une fois le mélange fait.", function( c ) { p.fermerL = c; } );
   d.onExport = function() { elExport( p ); };
   d.validate = function() { return ( p.etoilesL && p.etoilesRGB ) ? "" : "Choisis les deux images d'étoiles."; };
   d.finish();
   return d.execute();
}

// Échantillons non nuls de L_stars (une ligne sur pas) et luminosité moyenne
// de RGB_stars sur les mêmes lignes.
function elSamples( lImg, rImg, pas )
{
   let w = lImg.width, h = lImg.height;
   let bl = new Float32Array( w ), b0 = new Float32Array( w ), b1 = new Float32Array( w ), b2 = new Float32Array( w );
   let vals = [], n = 0, sumY = 0;
   for ( let y = 0; y < h; y += pas )
   {
      let r = new Rect( 0, y, w, y + 1 );
      lImg.getSamples( bl, r, 0 );
      rImg.getSamples( b0, r, 0 );
      rImg.getSamples( b1, r, 1 );
      rImg.getSamples( b2, r, 2 );
      for ( let x = 0; x < w; ++x )
      {
         if ( bl[x] > 0 )
            vals.push( bl[x] );
         sumY += 0.2126*b0[x] + 0.7152*b1[x] + 0.0722*b2[x];
      }
      n += w;
   }
   return { vals: vals, n: n, meanY: sumY/n };
}

function elMeanStretched( s, a )
{
   let k = Math.pow( 3, a ), sum = 0;
   for ( let i = 0; i < s.vals.length; ++i )
   {
      let x = s.vals[i];
      sum += k*x/((k - 1)*x + 1);
   }
   return sum/s.n;
}

// a dans [0, 12] tel que moyenne de L_stars étirée = moyenne de la luminance de RGB_stars.
function elAutoAmount( s )
{
   if ( s.vals.length == 0 || s.meanY <= 0 )
      return 6;
   if ( elMeanStretched( s, 0 ) >= s.meanY )
      return 0;
   if ( elMeanStretched( s, 12 ) <= s.meanY )
      return 12;
   let lo = 0, hi = 12;
   for ( let i = 0; i < 30; ++i )
   {
      let m = (lo + hi)/2;
      if ( elMeanStretched( s, m ) < s.meanY )
         lo = m;
      else
         hi = m;
   }
   return (lo + hi)/2;
}

function etoilesL( p )
{
   let lw = ImageWindow.windowById( p.etoilesL );
   let rw = ImageWindow.windowById( p.etoilesRGB );
   if ( lw.isNull )
   {
      console.warningln( EL_TITLE + " : vue " + p.etoilesL + " introuvable (SXT_L_lineaire l'a-t-elle créée ?) : étoiles RGB inchangées." );
      return;
   }
   if ( rw.isNull )
   {
      console.warningln( EL_TITLE + " : vue " + p.etoilesRGB + " introuvable : rien n'est fait." );
      return;
   }
   let lImg = lw.mainView.image, rImg = rw.mainView.image;
   if ( !rImg.isColor )
      throw new Error( EL_TITLE + " : " + p.etoilesRGB + " doit être en couleur." );
   if ( lImg.isColor )
      throw new Error( EL_TITLE + " : " + p.etoilesL + " doit être en gris (étoiles de L)." );
   if ( lImg.width != rImg.width || lImg.height != rImg.height )
      throw new Error( EL_TITLE + " : " + p.etoilesL + " et " + p.etoilesRGB + " n'ont pas la même taille (images non alignées ?)." );
   if ( p.partL <= 0 )
   {
      console.noteln( EL_TITLE + " : part de L = 0, étoiles RGB inchangées." );
      if ( p.fermerL )
         lw.forceClose();
      return;
   }

   // 1. étirement de L_stars (automatique : même luminosité moyenne que RGB_stars)
   let a = p.amount;
   if ( p.auto )
   {
      let s = elSamples( lImg, rImg, Math.max( 1, Math.round( lImg.height/1200 ) ) );
      a = elAutoAmount( s );
      console.noteln( EL_TITLE + " : étirement automatique de " + p.etoilesL + " : amount " + a.toFixed( 2 ) +
                      " (luminosité moyenne de " + p.etoilesRGB + " " + s.meanY.toFixed( 5 ) + ")." );
   }
   let k = Math.pow( 3, a );
   let f = "(" + k + "*$T)/((" + k + " - 1)*$T + 1)";

   // 2. luminance mélangée, calculée sur L_stars (gris) dans une image cachée
   let mixId = "etoiles_Lmix";
   cwCloseWindow( mixId );
   let id = p.etoilesRGB;
   let M = new PixelMath;
   M.expression = p.partL + "*" + f + " + " + (1 - p.partL) + "*(0.2126*" + id + "[0] + 0.7152*" + id + "[1] + 0.0722*" + id + "[2])";
   M.useSingleExpression = true;
   M.createNewImage = true;
   M.showNewImage = false;
   M.newImageId = mixId;
   M.newImageColorSpace = PixelMath.prototype.Gray;
   M.newImageSampleFormat = PixelMath.prototype.f32;
   M.rescale = false;
   M.truncate = true;
   M.executeOn( lw.mainView );
   let mix = ImageWindow.windowById( mixId );
   if ( mix.isNull )
      throw new Error( EL_TITLE + " : luminance mélangée non créée (voir la console)." );

   // 3. LRGBCombination : luminance seule sur RGB_stars (copie puis recopie : Ctrl+Z)
   let avant = rImg.mean();
   try
   {
      cwApplyOnCopy( rw.mainView, function( c )
      {
         let C = new LRGBCombination;
         C.channels = [ [ false, "", 1 ], [ false, "", 1 ], [ false, "", 1 ], [ true, mixId, 1 ] ];
         C.mL = 0.5;
         C.mc = p.saturation;
         C.clipHighlights = false;
         C.noiseReduction = false;
         if ( !C.executeOn( c ) )
            throw new Error( EL_TITLE + " : LRGBCombination a échoué (voir la console)." );
      } );
   }
   finally
   {
      mix.forceClose();
   }

   // 4. fermeture
   if ( p.fermerL )
      lw.forceClose();
   console.noteln( EL_TITLE + " : " + id + " reçoit la luminance " + p.partL + " × " + p.etoilesL + " (amount " + a.toFixed( 2 ) + ") + " +
                   (1 - p.partL).toFixed( 2 ) + " × luminance RGB ; moyenne " + avant.toFixed( 5 ) + " -> " + rw.mainView.image.mean().toFixed( 5 ) +
                   ( p.fermerL ? " ; " + p.etoilesL + " fermée." : "." ) );
}

function etoilesLMain()
{
   let p = elParams();
   if ( cwWantsDialog() )
   {
      if ( !elDialog( p ) )
         return;
      cwRun( EL_TITLE, function() { etoilesL( p ); } );
      return;
   }
   etoilesL( p );
}

etoilesLMain();
