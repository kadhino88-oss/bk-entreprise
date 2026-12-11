# -*- coding: utf-8 -*-
"""Page d'acquisition locale pour les offres de création et refonte de sites web."""
from bk_build import page_hero

PAGE = "creation-site-web-geneve.html"
TITLE = "Création de site web à Genève dès 790 CHF | BK Entreprise"
DESC = ("Création ou refonte de site web à Genève : landing page dès 790 CHF, site vitrine dès 1 490 CHF, "
        "boutique dès 2 490 CHF. Devis clair pour PME en Suisse et France.")
OG = "images/project-tresorsbyninel.jpg"


def body():
    return page_hero(
        eyebrow="Création de site web · Genève",
        title_html='Un site web professionnel pour <span class="it">présenter votre activité et recevoir des demandes</span>',
        lead=("BK Entreprise conçoit des landing pages, sites vitrines et boutiques en ligne pour les PME et "
              "indépendants. Basée à Genève, l’équipe travaille à distance en Suisse et en France, avec des "
              "rendez-vous sur place à Genève et dans les villes proches selon le projet."),
        cta1=("#offres", "Comparer les offres"),
        cta2=("contact.html?prestation=Site%20web#formulaire", "Parler de mon site"),
    ) + """
<section class="sec sec--sand" id="offres">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Offres à prix fixes · CHF</span>
      <h2 class="h-lg" style="margin-top:20px;">Choisir le bon format <span class="it">pour votre objectif</span></h2>
      <p class="lead" style="margin-top:16px;">Le périmètre, le calendrier et les frais éventuels liés aux services externes sont confirmés dans une proposition avant le démarrage.</p>
    </div>
    <div class="growth-grid" style="margin-top:30px;">
      <article class="card">
        <span class="eyebrow">START</span>
        <h3 class="card__t" style="margin-top:12px;">Une landing page claire</h3>
        <p class="card__d">Une page pour présenter une offre ou une activité, guider le visiteur vers un contact et s’afficher correctement sur mobile.</p>
        <p class="h-md" style="margin-top:18px;">790 CHF</p>
        <a class="link-arrow" href="contact.html?prestation=Site%20web&amp;pack=START#formulaire">Demander START</a>
      </article>
      <article class="card">
        <span class="eyebrow">BUSINESS</span>
        <h3 class="card__t" style="margin-top:12px;">Un site vitrine jusqu’à 5 pages</h3>
        <p class="card__d">Une structure complète, des textes commerciaux, un parcours de contact et des bases SEO locales renforcées.</p>
        <p class="h-md" style="margin-top:18px;">1 490 CHF</p>
        <a class="link-arrow" href="contact.html?prestation=Site%20web&amp;pack=BUSINESS#formulaire">Demander BUSINESS</a>
      </article>
      <article class="card">
        <span class="eyebrow">E-COMMERCE</span>
        <h3 class="card__t" style="margin-top:12px;">Une boutique prête à vendre</h3>
        <p class="card__d">Catalogue, panier, paiement et configuration de vente en ligne. Les coûts d’outils tiers éventuels sont indiqués séparément.</p>
        <p class="h-md" style="margin-top:18px;">2 490 CHF</p>
        <a class="link-arrow" href="contact.html?prestation=Site%20web&amp;pack=E-COMMERCE#formulaire">Demander E-COMMERCE</a>
      </article>
    </div>
    <p style="margin-top:20px;">Vous cherchez un suivi après mise en ligne ? <a class="link-arrow" href="tarifs.html">Voir les abonnements et prestations mensuelles</a></p>
  </div>
</section>

<section class="sec sec--cream" id="methode">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Une méthode lisible</span>
      <h2 class="h-lg" style="margin-top:20px;">Du besoin à la mise en ligne <span class="it">sans zone floue</span></h2>
    </div>
    <div class="steps" style="margin-top:28px;">
      <div class="step"><div class="step__n">01</div><div class="step__t">Cadrer</div><div class="step__d">Objectif, clients visés, contenu disponible, budget et échéance.</div></div>
      <div class="step"><div class="step__n">02</div><div class="step__t">Structurer</div><div class="step__d">Pages, message, appels à l’action et informations utiles au visiteur.</div></div>
      <div class="step"><div class="step__n">03</div><div class="step__t">Concevoir</div><div class="step__d">Direction visuelle et affichage mobile validés avant la mise en ligne.</div></div>
      <div class="step"><div class="step__n">04</div><div class="step__t">Construire</div><div class="step__d">Développement, contenus, formulaire et réglages techniques convenus.</div></div>
      <div class="step"><div class="step__n">05</div><div class="step__t">Vérifier</div><div class="step__d">Contrôle des liens, formulaires, affichage mobile et éléments SEO prévus au devis.</div></div>
    </div>
    <div class="growth-actions" style="margin-top:28px;">
      <a class="btn btn--gold" href="portfolio.html">Voir les réalisations</a>
      <a class="btn btn--ghost" href="services-it.html">Découvrir les autres services IT</a>
    </div>
  </div>
</section>

<section class="sec sec--night" id="projets-web">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Exemples de livrables</span>
      <h2 class="h-lg" style="margin-top:20px;">Des projets réels, <span class="it">décrits sans chiffres inventés</span></h2>
      <p class="lead" style="margin-top:16px;">Consultez les études de cas et les éléments réalisés. Aucun volume de ventes ou de trafic n’est attribué sans mesure vérifiable.</p>
    </div>
    <div class="growth-grid" style="margin-top:30px;">
      <article class="card">
        <div class="shot shot--4x3"><img src="images/project19.jpg" alt="Restaurant Le Baron — site web, identité visuelle et supports" width="1200" height="900" loading="lazy"></div>
        <h3 class="card__t" style="margin-top:18px;">Restaurant Le Baron</h3>
        <p class="card__d">Site web, identité visuelle et supports imprimés.</p>
        <a class="link-arrow" href="projets-web.html#baron">Voir les livrables</a>
      </article>
      <article class="card">
        <div class="shot shot--4x3"><img src="images/project25.jpg" alt="Market Les Saveurs d’Afrik — site web et identité visuelle" width="1200" height="900" loading="lazy"></div>
        <h3 class="card__t" style="margin-top:18px;">Market Les Saveurs d’Afrik</h3>
        <p class="card__d">Site web, logo et déclinaisons de l’identité visuelle.</p>
        <a class="link-arrow" href="projets-web.html#market">Voir les livrables</a>
      </article>
      <article class="card">
        <div class="shot shot--4x3"><img src="images/project-tresorsbyninel.jpg" alt="Trésors By Ninel — boutique e-commerce" width="1200" height="900" loading="lazy"></div>
        <h3 class="card__t" style="margin-top:18px;">Trésors By Ninel</h3>
        <p class="card__d">Boutique Shopify avec catalogue, panier, paiement et livraison.</p>
        <a class="link-arrow" href="projets-web.html#ninel">Voir les livrables</a>
      </article>
    </div>
  </div>
</section>

<section class="sec sec--sand" id="questions">
  <div class="wrap">
    <span class="eyebrow">Questions fréquentes · Genève</span>
    <h2 class="h-lg" style="margin-top:20px;">Avant de créer <span class="it">votre site web</span></h2>
    <div class="growth-grid" style="margin-top:30px;">
      <article class="card"><h3 class="card__t">Combien coûte un site web à Genève ?</h3><p class="card__d">START est à 790 CHF pour une landing page, BUSINESS à 1 490 CHF pour un site vitrine jusqu’à cinq pages, et E-COMMERCE à 2 490 CHF pour une boutique standard. Le devis fixe le périmètre et les éventuels frais externes.</p></article>
      <article class="card"><h3 class="card__t">Puis-je faire créer mon site si je ne suis pas à Genève ?</h3><p class="card__d">Oui. Les projets peuvent avancer à distance en Suisse et en France. BK Entreprise est basée à Genève et convient des rendez-vous sur place à Genève et dans les villes proches selon le projet.</p></article>
      <article class="card"><h3 class="card__t">Le SEO garantit-il une première place sur Google ?</h3><p class="card__d">Non. Une structure et des contenus SEO adaptés facilitent l’exploration et la compréhension du site, mais le classement dépend aussi de la concurrence, de la demande et de la réputation. Aucun rang n’est garanti.</p></article>
      <article class="card"><h3 class="card__t">Le domaine et l’hébergement sont-ils inclus ?</h3><p class="card__d">Les services tiers et leurs frais éventuels sont précisés dans le devis. Le tarif et le périmètre convenus sont confirmés avant le démarrage.</p></article>
    </div>
    <div class="growth-actions" style="margin-top:28px;">
      <a class="btn btn--gold" href="contact.html?prestation=Site%20web&amp;pack=BUSINESS#formulaire">Décrire mon projet</a>
      <a class="btn btn--ghost" href="tarifs.html">Voir tous les tarifs</a>
    </div>
  </div>
</section>
"""
