# -*- coding: utf-8 -*-
"""Page Réalisations — les créations avec leurs noms exacts + les vidéos (compte réel = len(data-realisations.json), jamais codé en dur)."""
from bk_build import CTA_FINAL, realisations, media_class, grands_projets, grand_projet_card

PAGE  = "portfolio.html"
TITLE = "Portfolio web et applications à Genève | BK Entreprise"
DESC  = ("Sites web, e-commerce, applications et projets de marque de BK Entreprise à Genève : "
         "démonstrations consultables, une application en cours et 26 créations graphiques classées.")
OG    = "images/case-bk-ai-workers.png"

# Ordre d'affichage des filtres
CATS = ["Identité", "Communication", "Événementiel", "Associatif",
        "Restauration", "Beauté", "Sport", "Édition"]


def body():
    data = realisations()
    items = data["realisations"]
    videos = data["videos"]

    # --- barre de filtres ---
    def slug(c):
        import unicodedata
        s = unicodedata.normalize("NFKD", c).encode("ascii", "ignore").decode().lower()
        return s.replace(" ", "-")

    chips = ['<button class="chip is-on" data-f="*" data-slug="tout">Tout <span style="opacity:.6">%d</span></button>' % len(items)]
    ancres = ['<span id="creations-liste"></span>']
    for c in CATS:
        n = sum(1 for i in items if i["cat"] == c)
        if n:
            chips.append('<button class="chip" data-f="%s" data-slug="%s">%s <span style="opacity:.6">%d</span></button>'
                         % (c, slug(c), c, n))
            # ancre profonde : portfolio.html#identite active le filtre Identité
            ancres.append('<span id="%s" style="display:block;height:0;scroll-margin-top:120px;"></span>' % slug(c))
    filtre = "".join(ancres) + '<div class="chips" data-filter-bar>%s</div>' % "".join(chips)

    # --- grille des réalisations ---
    cards = []
    for k, it in enumerate(items):
        delay = " rv-d%d" % ((k % 3) + 1)
        cards.append(f"""
      <figure class="car__item rv{delay}" data-cat="{it['cat']}" style="flex:none;width:auto;">
        <div class="car__media{media_class(it['titre'])}" style="aspect-ratio:4/5;">
          <img src="{it['img']}" alt="{it['titre']} — réalisation BK Entreprise" loading="lazy">
        </div>
        <figcaption class="car__cap">
          <div class="car__cat">{it['cat']}</div>
          <div class="car__t">{it['titre']}</div>
        </figcaption>
      </figure>""")
    grille = "".join(cards)

    # --- vidéos ---
    vids = []
    for k, v in enumerate(videos):
        poster = ' poster="images/hero-poster.jpg"' if "hero" in v["src"] else ""
        vids.append(f"""
        <figure class="shot shot--16x9 rv rv-d{(k % 3) + 1}" style="margin:0;">
          <video src="{v['src']}"{poster} controls preload="metadata" playsinline
                 aria-label="{v['titre']} — BK Entreprise"></video>
        </figure>""")
    videos_html = "".join(vids)
    projects = grands_projets()
    digital_projects = [p for p in projects if p.get("project_type") == "digital"]
    brand_projects = [p for p in projects if p.get("project_type") == "brand"]
    digital_cards = "".join(grand_projet_card(gp, i) for i, gp in enumerate(digital_projects))
    brand_cards = "".join(grand_projet_card(gp, i + len(digital_projects)) for i, gp in enumerate(brand_projects))
    in_progress = sum(1 for p in digital_projects if "cours" in p.get("status", "").lower())

    return f"""
<section class="hero hero--split portfolio-hero">
  <div class="wrap">
    <div class="portfolio-hero__copy">
      <span class="eyebrow rv">Portfolio · BK Entreprise à Genève</span>
      <h1 class="h-xl hero__title rv rv-d1">Sites, applications et <span class="it">projets de marque.</span></h1>
      <p class="hero__sub rv rv-d2">Sites, applications et automatisations conçus pour de vrais usages. Retrouvez les projets en ligne, les démonstrations consultables et l’application actuellement en finalisation.</p>
      <div class="hero__cta rv rv-d3">
        <a class="btn btn--gold" href="#grands-projets">Voir les projets numériques <span class="arr" aria-hidden="true">↗</span></a>
        <a class="btn btn--ghost" href="contact.html">Parler de mon projet</a>
      </div>
      <div class="hero__stats portfolio-hero__stats rv rv-d4" aria-label="Repères du portfolio">
        <div class="stat"><div class="stat__n">{len(digital_projects)}</div><div class="stat__l">projets numériques</div></div>
        <div class="stat"><div class="stat__n">{len(items)}</div><div class="stat__l">créations graphiques</div></div>
        <div class="stat"><div class="stat__n">{in_progress}</div><div class="stat__l">projet en cours</div></div>
      </div>
    </div>
    <figure class="pv portfolio-hero__preview rv rv-d2">
      <div class="pv__bar" aria-hidden="true"><i></i><i></i><i></i><span class="pv__url">bk-ai-workers.com</span></div>
      <img class="pv__shot" src="images/case-bk-ai-workers.png" alt="Page d’accueil publique de la plateforme BK AI Workers" fetchpriority="high">
      <figcaption class="pv__cap"><b>BK-AI-WORKERS</b><span>Plateforme IA en exploitation</span></figcaption>
    </figure>
  </div>
</section>

<!-- ===== GRANDS PROJETS ===== -->
<section class="sec sec--night" id="grands-projets">
  <div class="wrap">
    <div class="sec-head rv" style="max-width:820px;">
      <span class="eyebrow">01 — Grands projets</span>
      <h2 class="h-lg" style="margin-top:22px;">Des produits numériques <span class="it">en situation réelle.</span></h2>
      <p class="lead">Projets actifs, démonstrations et travail en cours : chaque statut est précisé. Ouvrez les réalisations disponibles pour les consulter.</p>
    </div>
    <div class="gp__grid rv rv-d1">{digital_cards}</div>
  </div>
</section>

<!-- ===== PROJETS DE MARQUE ===== -->
<section class="sec" id="projets-marque">
  <div class="wrap">
    <div class="sec-head rv" style="max-width:820px;">
      <span class="eyebrow">02 — Projets de marque</span>
      <h2 class="h-lg" style="margin-top:22px;">Des univers cohérents <span class="it">sur leurs supports.</span></h2>
      <p class="lead">Identités et supports réalisés pour des activités locales. Les visuels détaillés sont présentés dans la galerie ci-dessous.</p>
    </div>
    <div class="gp__grid rv rv-d1">{brand_cards}</div>
  </div>
</section>

<!-- ===== GRILLE DES CRÉATIONS ===== -->
<section class="sec" id="creations">
  <div class="wrap">
    <div class="sec-head rv" style="max-width:none;display:flex;flex-wrap:wrap;gap:24px;align-items:flex-end;justify-content:space-between;">
      <div style="max-width:620px;">
        <span class="eyebrow">03 — Créations graphiques</span>
        <h2 class="h-lg" style="margin-top:22px;">Identités, campagnes <span class="it">et supports.</span></h2>
        <p class="lead" style="margin-top:14px;">Une sélection organisée par type de création. Cliquez sur un filtre pour parcourir les réalisations correspondantes.</p>
      </div>
    </div>

    <div class="rv rv-d1" style="margin-bottom:36px;--tx-inv:var(--tx);--line-dark:var(--line);">
      {filtre}
    </div>

    <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:22px;">{grille}
    </div>
  </div>
</section>

<!-- ===== CONTENUS VIDÉO ===== -->
<section class="sec sec--night" id="video">
  <div class="halo halo--warm" style="width:520px;height:520px;top:-160px;right:-160px;"></div>
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">04 — Contenus vidéo</span>
      <h2 class="h-lg" style="margin-top:22px;">L'image <span class="it">en mouvement.</span></h2>
      <p class="lead">Montages, présentations et formats courts produits pour les réseaux et les campagnes.</p>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px;">{videos_html}
    </div>
  </div>
</section>
""" + CTA_FINAL
