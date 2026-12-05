// ----------------------------------------------------------------------------
// Fond_homogene.js — rend le fond du ciel homogène sous un seuil de luminosité
// (taches de luminosité et / ou de couleur lissées), sans toucher au sujet.
// ----------------------------------------------------------------------------
// Sur l'image étirée SANS étoiles (sinon le flou étale les étoiles) :
//   1. copie floutée : MultiscaleLinearTransform, couches 1 à « couches »
//      (6 par défaut) désactivées, résidu seul gardé (~64 px et plus) ;
//   2. poids w tiré de la luminance YB de la copie floutée (limite lisse, ne
//      suit pas le bruit) : w = 1 sous seuil − transition/2, 0 au-dessus de
//      seuil + transition/2 (seuil 0,10, transition 0,04 : effet entier
//      sous 0,08, rien au-dessus de 0,12) ; w × force ;
//   3. selon le mode (Y : luminance du pixel, B : copie floutée) :
//        luminosite : $T + (YB − Y) × w      (couleur gardée)
//        couleur    : $T + ((B − YB) − ($T − Y)) × w   (luminosité gardée)
//        tout       : $T + (B − $T) × w      (fond remplacé par sa version lissée)
// Seuil ABSOLU (valeur de pixel), pas relatif au fond mesuré (différent de
// Fond_desature et Taches_fond). Demande de l'utilisateur, 5 décembre 2026
// (« homogénéiser le fond du ciel en luminance et/ou en chrominance en
// dessous d'une certaine valeur, genre 0.10 »). Non testé dans PixInsight.
//
// Installation (Mac et PC) : dans src/scripts/clodoweg de PixInsight.
// ----------------------------------------------------------------------------

#feature-id    Fond_homogene : clodoweg > Fond homogène
#feature-info  Lisse le fond du ciel sous un seuil de luminosité (taches de \
   luminosité et / ou de couleur), sans toucher au sujet.

#include "clodoweg_ui.jsh"

#define TITLE "Fond homogène"
#define FH_APERCU "FH_apercu"

function fhParams()
{
   let m = cwParam( "mode", "tout" );
   if ( m != "luminosite" && m != "couleur" )
      m = "tout";
   return { mode: m, seuil: parseFloat( cwParam( "seuil", "0.10" ) ), transition: parseFloat( cwParam( "transition", "0.04" ) ),
            force: parseFloat( cwParam( "force", "0.80" ) ), couches: parseInt( cwParam( "couches", "6" ) ) };
}

function fhExport( p )
{
   Parameters.set( "mode", p.mode );
   Parameters.set( "seuil", p.seuil.toFixed( 3 ) );
   Parameters.set( "transition", p.transition.toFixed( 3 ) );
   Parameters.set( "force", p.force.toFixed( 2 ) );
   Parameters.set( "couches", p.couches.toFixed( 0 ) );
}

function fhProcess( view, p, name )
{
   let Y = "(0.2126*$T[0] + 0.7152*$T[1] + 0.0722*$T[2])";
   let YB = "(0.2126*fh_flou[0] + 0.7152*fh_flou[1] + 0.0722*fh_flou[2])";

   // 1. copie floutée : résidu de MultiscaleLinearTransform seul
   let bw = cwPixelMathNew( view, "$T", "fh_flou" );
   let L = new MultiscaleLinearTransform;
   let layers = [];
   // enabled, biasEnabled, bias, noiseReductionEnabled, noiseReductionThreshold, noiseReductionAmount, noiseReductionIterations
   for ( let k = 0; k < p.couches; ++k )
      layers.push( [ false, true, 0.000, false, 3.000, 1.00, 1 ] );
   layers.push( [ true, true, 0.000, false, 3.000, 1.00, 1 ] );   // résidu
   L.layers = layers;
   if ( !L.executeOn( bw.mainView ) )
   {
      bw.forceClose();
      throw new Error( TITLE + " : MultiscaleLinearTransform a échoué (voir la console)." );
   }

   // 2. poids : 1 sous seuil − transition/2, 0 au-dessus de seuil + transition/2
   let t = Math.max( 0.001, p.transition );
   let hi = p.seuil + t/2;
   let w = "(min(1, max(0, (" + hi.toFixed( 6 ) + " - " + YB + ")/" + t.toFixed( 6 ) + "))*" + p.force.toFixed( 3 ) + ")";

   // 3. mélange selon le mode
   let e;
   if ( p.mode == "luminosite" )
      e = "$T + (" + YB + " - " + Y + ")*" + w;
   else if ( p.mode == "couleur" )
      e = "$T + ((fh_flou - " + YB + ") - ($T - " + Y + "))*" + w;
   else
      e = "$T + (fh_flou - $T)*" + w;
   let P = new PixelMath;
   P.expression = e;
   P.useSingleExpression = true;
   P.createNewImage = false;
   P.rescale = false;
   P.truncate = true;
   let ok = P.executeOn( view );
   bw.forceClose();
   if ( !ok )
      throw new Error( TITLE + " : PixelMath a échoué (voir la console)." );
   console.noteln( TITLE + " : " + name + " mode " + p.mode + " ; fond lissé sous " + (p.seuil - t/2).toFixed( 3 ) +
                   ", rien au-dessus de " + hi.toFixed( 3 ) + " (force " + p.force.toFixed( 2 ) + ", couches " + p.couches + ")." );
}

function fhDialog( p, view )
{
   let d = new CWDialog( TITLE, "<b>Fond homogène</b> : sous le seuil, le fond du ciel est remplacé par une version très floutée " +
                         "(luminosité, couleur ou les deux) ; au-dessus, rien ne change. Sur l'image étirée SANS étoiles.", "Transition :" );
   let sel = { view: view };
   let modes = [ "tout", "luminosite", "couleur" ];
   d.viewList( "Image :", view, "Image couleur étirée, sans étoiles.", function( v ) { sel.view = v; } );
   d.combo( "Mode :", [ "les deux : luminosité et couleur", "luminosité seule (couleur gardée)", "couleur seule (luminosité gardée)" ],
            Math.max( 0, modes.indexOf( p.mode ) ), "Les deux peut rendre le fond un peu plastique : essaie aussi luminosité seule.",
            function( k ) { p.mode = modes[ k ]; } );
   d.numeric( "Seuil :", 0.02, 0.40, 3, p.seuil, "Valeur de pixel (luminance floutée) sous laquelle le fond est lissé ; 0,10 par défaut.", function( v ) { p.seuil = v; } );
   d.numeric( "Transition :", 0.005, 0.20, 3, p.transition, "Largeur du passage doux autour du seuil (0,04 : entier sous 0,08, rien au-dessus de 0,12).", function( v ) { p.transition = v; } );
   d.numeric( "Force :", 0.10, 1.00, 2, p.force, "1 = fond entièrement lissé ; 0,80 par défaut (un peu de grain gardé).", function( v ) { p.force = v; } );
   d.numeric( "Couches :", 4, 8, 0, p.couches, "Taille des taches lissées : 6 = ~64 px ; 7 pour de plus grandes taches.", function( v ) { p.couches = Math.round( v ); } );
   d.button( "Aperçu", "Applique sur une copie affichée dans la vue FH_apercu ; l'image ne change pas.", function()
   {
      if ( sel.view == null || sel.view.isNull || !sel.view.image.isColor )
         return;
      cwRun( TITLE, function()
      {
         cwCloseWindow( FH_APERCU );
         let w = cwPixelMathNew( sel.view, "$T", FH_APERCU );
         fhProcess( w.mainView, p, FH_APERCU );
         w.show();
         w.zoomToFit();
      } );
   } );
   d.onExport = function() { fhExport( p ); };
   d.validate = function()
   {
      if ( sel.view == null || sel.view.isNull ) return "Choisis l'image.";
      if ( !sel.view.image.isColor ) return "L'image doit être en couleur.";
      return "";
   };
   d.finish();
   let ok = d.execute();
   cwCloseWindow( FH_APERCU );
   return ok ? sel.view : null;
}

function main()
{
   let p = fhParams();
   if ( cwWantsDialog() )
   {
      let view = fhDialog( p, cwDefaultView() );
      if ( view != null )
         cwRun( TITLE, function() { cwApplyOnCopy( view, function( c ) { fhProcess( c, p, view.id ); } ); } );
      return;
   }
   let view = Parameters.isViewTarget ? Parameters.targetView : ImageWindow.activeWindow.mainView;
   if ( view.isNull )
      throw new Error( TITLE + " : aucune image." );
   if ( !view.image.isColor )
   {
      console.warningln( TITLE + " : " + view.id + " n'est pas en couleur, rien n'est fait." );
      return;
   }
   cwApplyOnCopy( view, function( c ) { fhProcess( c, p, view.id ); } );
}

main();
