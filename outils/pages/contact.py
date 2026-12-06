# -*- coding: utf-8 -*-
"""Page Contact — formulaire vivant, numéro suisse officiel, aucune trace de l'ancien numéro français."""
from bk_build import page_hero

PAGE  = "contact.html"
TITLE = "Contact et demande de devis | BK Entreprise"
DESC  = ("Contactez BK Entreprise, agence digitale basée à Genève, pour un site web, une identité visuelle, "
         "de la communication, de l'IT, du conseil ou des agents IA. +41 79 934 99 46 — contact@bk-entreprise.com")
OG    = "images/apercu-tresorsbyninel.jpg"

def body():

    return page_hero(
        eyebrow="Parlons-en",
        title_html='Présentez-nous <span class="it">votre projet</span>',
        lead=("Votre activité, votre objectif et vos coordonnées suffisent pour démarrer. Expliquez ce que vous souhaitez "
              "construire, améliorer ou développer. On part de là."),
        cta1=("#formulaire", "Décrire mon projet"),
        cta2=("tel:+41799349946", "+41 79 934 99 46"),
    ) + f"""
<!-- ===== FORMULAIRE ===== -->
<section class="sec sec--night" id="formulaire" style="padding-top:clamp(56px,6vw,88px);">
  <div class="wrap">
    <div class="split split--wide" style="align-items:start;">

      <form class="rv contact-form" method="POST" action="https://formsubmit.co/bkentreprise88@gmail.com">
        <input type="hidden" name="_next" value="https://www.bk-entreprise.com/merci.html">
        <input type="hidden" name="_subject" value="Nouvelle demande depuis bk-entreprise.com">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="true">
        <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
        <fieldset class="contact-choices" id="prestations"><legend>1. Quelle prestation vous intéresse ? *</legend><div class="contact-options"><label class="contact-option" for="sujet-0"><input type="radio" id="sujet-0" name="sujet" value="Site web" required><span><strong>Site web</strong><small>Création ou refonte</small></span></label><label class="contact-option" for="sujet-1"><input type="radio" id="sujet-1" name="sujet" value="Application" required><span><strong>Application</strong><small>Web ou mobile</small></span></label><label class="contact-option" for="sujet-2"><input type="radio" id="sujet-2" name="sujet" value="Référencement SEO" required><span><strong>Référencement SEO</strong><small>Visibilité sur Google</small></span></label><label class="contact-option" for="sujet-3"><input type="radio" id="sujet-3" name="sujet" value="IA / Automatisation" required><span><strong>IA / Automatisation</strong><small>Tâches et outils métier</small></span></label><label class="contact-option" for="sujet-4"><input type="radio" id="sujet-4" name="sujet" value="Design" required><span><strong>Design</strong><small>Logo et identité visuelle</small></span></label><label class="contact-option" for="sujet-5"><input type="radio" id="sujet-5" name="sujet" value="Communication" required><span><strong>Communication</strong><small>Contenus et supports</small></span></label><label class="contact-option" for="sujet-6"><input type="radio" id="sujet-6" name="sujet" value="IT" required><span><strong>IT</strong><small>Assistance et infrastructure</small></span></label><label class="contact-option" for="sujet-7"><input type="radio" id="sujet-7" name="sujet" value="Conseil" required><span><strong>Conseil</strong><small>Cadrage et stratégie</small></span></label><label class="contact-option" for="sujet-8"><input type="radio" id="sujet-8" name="sujet" value="Événementiel" required><span><strong>Événementiel</strong><small>Communication événementielle</small></span></label><label class="contact-option" for="sujet-9"><input type="radio" id="sujet-9" name="sujet" value="Autre" required><span><strong>Autre</strong><small>À préciser ensemble</small></span></label></div></fieldset>
<p id="pack-notice" class="contact-required" style="color:var(--gold-strong);font-weight:500;" hidden></p>
<fieldset class="contact-choices"><legend>2. Quel budget envisagez-vous ? (facultatif)</legend><p class="contact-required" style="margin:-8px 0 16px;"><a href="tarifs.html" style="color:var(--gold-strong);text-decoration:underline;text-underline-offset:3px;">Consulter la grille tarifaire</a></p><div class="contact-options"><label class="contact-option" for="budget-0"><input type="radio" id="budget-0" name="budget" value="À définir ensemble"><span><strong>À définir ensemble</strong></span></label><label class="contact-option" for="budget-1"><input type="radio" id="budget-1" name="budget" value="Moins de 1 500 CHF" data-cur-tpl="Moins de 1 500 {{c}}"><span><strong data-cur-tpl="Moins de 1 500 {{c}}">Moins de 1 500 CHF</strong></span></label><label class="contact-option" for="budget-2"><input type="radio" id="budget-2" name="budget" value="1 500 à 3 000 CHF" data-cur-tpl="1 500 à 3 000 {{c}}"><span><strong data-cur-tpl="1 500 à 3 000 {{c}}">1 500 à 3 000 CHF</strong></span></label><label class="contact-option" for="budget-3"><input type="radio" id="budget-3" name="budget" value="3 000 à 6 000 CHF" data-cur-tpl="3 000 à 6 000 {{c}}"><span><strong data-cur-tpl="3 000 à 6 000 {{c}}">3 000 à 6 000 CHF</strong></span></label><label class="contact-option" for="budget-4"><input type="radio" id="budget-4" name="budget" value="Plus de 6 000 CHF" data-cur-tpl="Plus de 6 000 {{c}}"><span><strong data-cur-tpl="Plus de 6 000 {{c}}">Plus de 6 000 CHF</strong></span></label></div></fieldset><label class="field contact-budget"><span>Ou indiquez votre montant en <span data-cur>CHF</span> (facultatif)</span><input type="number" name="budget_libre" min="0" step="1" inputmode="numeric" placeholder="Ex. 2500"><small>Une indication pour cadrer le projet, pas un engagement.</small></label>
<fieldset class="contact-choices"><legend>3. Comment nous avez-vous connu ? (facultatif)</legend><div class="contact-options"><label class="contact-option" for="origine_declaree-0"><input type="radio" id="origine_declaree-0" name="origine_declaree" value="Recherche Google"><span><strong>Recherche Google</strong></span></label><label class="contact-option" for="origine_declaree-1"><input type="radio" id="origine_declaree-1" name="origine_declaree" value="Google Maps"><span><strong>Google Maps</strong></span></label><label class="contact-option" for="origine_declaree-2"><input type="radio" id="origine_declaree-2" name="origine_declaree" value="Recommandation"><span><strong>Recommandation</strong></span></label><label class="contact-option" for="origine_declaree-3"><input type="radio" id="origine_declaree-3" name="origine_declaree" value="Instagram / Facebook / TikTok"><span><strong>Instagram / Facebook / TikTok</strong></span></label><label class="contact-option" for="origine_declaree-4"><input type="radio" id="origine_declaree-4" name="origine_declaree" value="Chat ou moteur IA"><span><strong>Chat ou moteur IA</strong></span></label><label class="contact-option" for="origine_declaree-5"><input type="radio" id="origine_declaree-5" name="origine_declaree" value="Autre"><span><strong>Autre</strong></span></label></div></fieldset>
<h2 class="h-md contact-details-title">4. Votre projet et vos coordonnées</h2><p class="contact-required">* Champs obligatoires : prestation, nom, e-mail et description du projet.</p>



        <label class="field">
          <span>Nom et prénom *</span>
          <input type="text" name="nom" required autocomplete="name" placeholder="Votre nom">
        </label>

        <div class="contact-row">
          <label class="field">
            <span>E-mail *</span>
            <input type="email" name="email" required autocomplete="email" placeholder="vous@exemple.com">
          </label>
          <label class="field">
            <span>Téléphone <em style="text-transform:none;letter-spacing:0;opacity:.6;">(facultatif)</em></span>
            <input type="tel" name="telephone" autocomplete="tel" placeholder="+41 …">
          </label>
        </div>

        <label class="field">
          <span>Votre activité et votre ville ou pays <em style="text-transform:none;letter-spacing:0;opacity:.6;">(facultatif)</em></span>
          <input type="text" name="activite" placeholder="Ex. restaurant à Lyon, boutique à Genève, cabinet à Abidjan…">
        </label>

        <label class="field">
          <span>Décrivez votre projet *</span>
          <textarea name="message" required
            placeholder="Votre objectif, ce qui existe déjà (site, logo, réseaux), et votre échéance si vous en avez une."></textarea>
        </label>

        <label class="field"><span>Votre site actuel (facultatif)</span><input type="url" name="site_actuel" placeholder="https://votre-site.ch" autocomplete="url"></label>

<input type="hidden" name="devise" id="devise-visiteur" value="CHF"><input type="hidden" name="offre_choisie" id="pack-demande" value=""><input type="hidden" name="page_demande" id="page-demande" value="contact.html"><input type="hidden" name="source_campagne" id="source-campagne" value="directe ou non renseignée">

        <p style="margin:16px 0">Après l’envoi, terminez la vérification anti-spam pour transmettre votre demande. En cas de difficulté, <a href="mailto:contact@bk-entreprise.com">écrivez-nous directement</a> ou appelez le <a href="tel:+41799349946">+41 79 934 99 46</a>.</p>
        <p id="contact-feedback" role="status" aria-live="polite" style="margin:16px 0;color:#f2cd7d"></p>
        <button class="btn btn--gold" type="submit" style="width:100%;justify-content:center;">
          Demander ma proposition
        </button>
        <p style="margin-top:16px;font-size:13px;color:var(--tx-inv-muted);">
          Vos informations et l’origine déclarée de votre demande servent à traiter votre projet et comprendre comment vous nous avez trouvé. <a href="politique-de-confidentialite.html">Politique de confidentialité</a>.
        </p>
      </form>

      <aside class="rv rv--r rv-d1">
        <div class="card" style="background:rgba(255,255,255,.05);">
          <div class="card__t">Par téléphone</div>
          <p class="card__d" style="font-size:1.15rem;margin-top:12px;">
            <a href="tel:+41799349946" style="color:var(--gold-strong);font-weight:600;">+41 79 934 99 46</a>
          </p>
        </div>

        <div class="card" style="background:rgba(255,255,255,.05);margin-top:20px;">
          <div class="card__t">Par email</div>
          <p class="card__d" style="margin-top:12px;">
            <a href="mailto:contact@bk-entreprise.com" style="color:var(--gold-strong);font-weight:600;">contact@bk-entreprise.com</a>
          </p>
        </div>

        <div class="card" style="background:rgba(255,255,255,.05);margin-top:20px;">
          <div class="card__t">Zone d’intervention</div>
          <p class="card__d" style="margin-top:12px;">
            Basée à Genève, BK Entreprise accompagne ses clients à distance en Suisse et en France. Déplacements chez le client à Genève et dans les villes proches, selon le projet.
          </p>
        </div>

        <div class="card" style="background:rgba(255,255,255,.05);margin-top:20px;">
          <div class="card__t">Réseaux</div>
          <div class="ftr__soc" style="margin-top:14px;">
            <a href="https://www.instagram.com/bk_entreprise7/" target="_blank" rel="noopener">Instagram</a>
            <a href="https://www.tiktok.com/@bkentreprise7" target="_blank" rel="noopener">TikTok</a>
            <a href="https://www.facebook.com/profile.php?id=61576414298574" target="_blank" rel="noopener">Facebook</a>
          </div>
        </div>

        <a class="card" href="portfolio.html" style="background:rgba(255,255,255,.05);margin-top:20px;display:block;">
          <div class="card__t">Avant d'écrire</div>
          <p class="card__d" style="margin-top:12px;">
            Découvrez une sélection de projets web, d’applications et de créations de marque dans notre portfolio.
          </p>
          <span class="link-arrow" style="margin-top:14px;">Voir le portfolio</span>
        </a>
      </aside>

    </div>
  </div>
</section>

<!-- ===== CE QUI SE PASSE ENSUITE ===== -->
<section class="sec sec--cream">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Ce qui se passe ensuite</span>
      <h2 class="h-lg" style="margin-top:22px;">Trois étapes, <span class="it">sans engagement</span></h2>
    </div>
    <div class="steps">
      <div class="step"><div class="step__n">01</div><div class="step__t">Échange</div><div class="step__d">Un appel ou un message suffit : on clarifie votre besoin, ce qui existe déjà (site, logo, réseaux) et votre échéance.</div></div>
      <div class="step"><div class="step__n">02</div><div class="step__t">Proposition</div><div class="step__d">Une direction claire, un périmètre écrit noir sur blanc et un budget réaliste — sans engagement de votre part à ce stade.</div></div>
      <div class="step"><div class="step__n">03</div><div class="step__t">Réalisation</div><div class="step__d">On construit par étapes, avec un point de validation avant de passer à la suivante.</div></div>
    </div>
  </div>
</section>
"""
