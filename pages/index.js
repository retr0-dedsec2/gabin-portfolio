import Head from 'next/head';
import { useEffect } from 'react';

const EMAIL = 'orvyn.pro.ai@gmail.com';
const SITE_URL = 'https://gabin-fr.vercel.app';
const DESCRIPTION =
  'Sites, automatisations IA et outils internes pour petites entreprises. Portfolio de Gabin, derrière Orvyn.';

const systems = [
  {
    id: 'orvyn',
    name: 'ORVYN',
    kind: "Studio d'automatisation IA",
    body:
      "Sites et automatisations pour petites entreprises : demandes entrantes, devis, relances, tri d'e-mails. Une offre pilote à 250 € pour tester un workflow ciblé, avec analyse, mise en place, tests et documentation.",
    tech: ['Nuxt', 'Tailwind', 'LLM', 'Automatisation'],
    linkLabel: 'Voir Orvyn sur Instagram',
    href: 'https://www.instagram.com/orvyn_off/',
  },
  {
    id: 'jarvis',
    name: 'JARVIS',
    kind: 'Assistant e-mail pour artisans et PME',
    body:
      "Il repère les demandes de devis dans une boîte mail, extrait les informations utiles et ajoute chaque demande au tableau de suivi. Testé sur des demandes fictives : quatre e-mails triés en moins de 25 secondes.",
    tech: ['TypeScript', 'Node.js', 'Gmail API', 'LLM'],
    linkLabel: 'Demander la démo de 10 minutes',
    href: `mailto:${EMAIL}?subject=D%C3%A9mo%20Jarvis%20%E2%80%94%2010%20minutes`,
  },
  {
    id: 'seek',
    name: 'SEEK',
    kind: 'SaaS en production',
    body:
      "Extraction de discussions publiques — Reddit, Hacker News, X — pour repérer ce que les fondateurs de SaaS cherchent à résoudre. En ligne depuis novembre 2026 : 31 comptes créés, 98 scans lancés.",
    tech: ['Next.js', 'PostgreSQL', 'Drizzle', 'Cloudflare'],
    linkLabel: 'Ouvrir Seek',
    href: 'https://seek-portfolio.vercel.app',
  },
  {
    id: 'orbit',
    name: 'ORBIT',
    kind: "Le poste de pilotage de l'activité",
    body:
      "Publication multi-réseaux via Buffer, CRM de prospection, garde-fous d'envoi, veille et mémoire de travail. 155 posts importés depuis novembre 2026.",
    tech: ['Node.js', 'SQLite', 'Python', 'Buffer'],
    linkLabel: 'Voir le code',
    href: 'https://github.com/retr0-dedsec2',
  },
];

const register = [
  { name: 'ORVYN', kind: "Studio d'automatisation", state: 'En ligne', meta: 'orvyn_off', href: 'https://www.instagram.com/orvyn_off/' },
  { name: 'JARVIS', kind: 'Assistant e-mail', state: 'Démo', meta: '10 min', href: '#methode' },
  { name: 'SEEK', kind: 'SaaS en production', state: 'En ligne', meta: '31 comptes', href: 'https://seek-portfolio.vercel.app' },
  { name: 'ORBIT', kind: 'Poste de pilotage', state: 'En service', meta: '155 posts', href: 'https://github.com/retr0-dedsec2' },
];

const facts = [
  { value: '250 €', label: 'offre pilote' },
  { value: '04', label: 'systèmes en service' },
  { value: '2026', label: 'dernière mise à jour' },
  { value: 'FR', label: 'basé en France' },
];

const steps = [
  {
    title: 'Le message est classé',
    body: 'demande de devis / information / hors sujet',
    artifact: 'statut: demande_devis',
  },
  {
    title: 'Les champs utiles sont extraits',
    body: 'entreprise, besoin, budget, échéance',
    artifact: 'entreprise: "…" · budget: "…"',
  },
  {
    title: 'Une ligne rejoint le suivi',
    body: 'statut, prochaine action, date',
    artifact: 'prochaine_action: relancer le 12/12',
  },
  {
    title: 'Un brouillon est préparé',
    body: 'relu et validé par un humain, jamais envoyé seul',
    artifact: 'envoi: manuel',
  },
];

const method = [
  {
    title: 'Cadrer',
    body: '30 minutes pour décrire la tâche, le volume, les outils et le résultat attendu.',
  },
  {
    title: 'Construire',
    body: 'Un workflow ciblé, connecté aux outils autorisés, testé sur vos cas réels.',
  },
  {
    title: 'Livrer',
    body: 'Documentation, limites connues, suivi. Pilote à 250 €, tarif et délai confirmés après étude de faisabilité.',
  },
];

const tools = [
  { group: 'Front', items: ['Next.js', 'Nuxt', 'React', 'Tailwind'] },
  { group: 'Back', items: ['TypeScript', 'Node.js', 'Python'] },
  { group: 'Données', items: ['PostgreSQL', 'Drizzle', 'SQLite'] },
  { group: 'Automatisation & déploiement', items: ['n8n', 'LLM APIs', 'Gmail API', 'Vercel', 'Cloudflare'] },
];

const jsonLd = {
  '@context': 'https://schema.org',
  '@type': 'Person',
  name: 'Gabin',
  jobTitle: 'Développeur — automatisations IA',
  email: EMAIL,
  url: SITE_URL,
  sameAs: [
    'https://github.com/retr0-dedsec2',
    'https://www.instagram.com/orvyn_off/',
    'https://x.com/Gabin53428403',
  ],
};

export default function Portfolio() {
  useEffect(() => {
    const root = document.documentElement;
    root.classList.add('js');

    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const targets = document.querySelectorAll('[data-reveal]');
    if (reduce || !('IntersectionObserver' in window)) {
      targets.forEach((el) => el.classList.add('in'));
      return undefined;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('in');
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: '0px 0px -6% 0px', threshold: 0.05 }
    );

    targets.forEach((el) => observer.observe(el));
    return () => observer.disconnect();
  }, []);

  return (
    <>
      <Head>
        <title>Gabin — automatisations IA et systèmes web</title>
        <meta name="description" content={DESCRIPTION} />
        <link rel="canonical" href={SITE_URL} />
        <meta name="theme-color" content="#0E1410" />
        <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
        <meta property="og:type" content="website" />
        <meta property="og:locale" content="fr_FR" />
        <meta property="og:site_name" content="Gabin" />
        <meta property="og:url" content={SITE_URL} />
        <meta property="og:title" content="Gabin — automatisations IA et systèmes web" />
        <meta property="og:description" content={DESCRIPTION} />
        <meta property="og:image" content={`${SITE_URL}/og.png`} />
        <meta property="og:image:width" content="1200" />
        <meta property="og:image:height" content="630" />
        <meta
          property="og:image:alt"
          content="Gabin — je construis les systèmes qui font le travail répétitif."
        />
        <meta name="twitter:card" content="summary_large_image" />
        <meta name="twitter:title" content="Gabin — automatisations IA et systèmes web" />
        <meta name="twitter:description" content={DESCRIPTION} />
        <meta name="twitter:image" content={`${SITE_URL}/og.png`} />
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      </Head>

      <a className="skip" href="#main">
        Aller au contenu
      </a>

      <header className="site-head">
        <div className="wrap site-head-inner">
          <a className="brand" href="#main">
            GABIN<span className="brand-dot" aria-hidden="true" />
          </a>
          <nav className="nav" aria-label="Navigation principale">
            <a href="#systemes">Systèmes</a>
            <a href="#methode">Méthode</a>
            <a href="#apropos">À propos</a>
            <a className="btn btn-small" href="#contact">Demander un pilote</a>
          </nav>
        </div>
      </header>

      <main id="main">
        <section className="hero" aria-labelledby="hero-title">
          <div className="wrap hero-grid">
            <div className="hero-copy">
              <p className="kicker">
                <span className="dot" aria-hidden="true" />
                Dossier technique · décembre 2026
              </p>
              <h1 id="hero-title">
                Je construis les systèmes qui font le travail répétitif.
              </h1>
              <p className="hero-lead">
                Sites, automatisations IA et outils internes pour petites entreprises. Je m’appelle
                Gabin, je suis derrière Orvyn, avec Gauthier et Erwan.
              </p>
              <div className="hero-actions">
                <a className="btn" href="#systemes">Voir les systèmes</a>
                <a className="link-ghost" href={`mailto:${EMAIL}`}>Écrire un e-mail ↗</a>
              </div>
              <p className="hero-note">Réponse écrite, avec une question ou une démo.</p>
            </div>

            <div className="register-block" data-reveal>
              <p className="register-caption">
                <span>Registre</span>
                <span>04 systèmes</span>
              </p>
              <table className="register" aria-label="État des systèmes">
                <caption className="sr-only">État des systèmes</caption>
                <tbody>
                  {register.map((row) => (
                    <tr key={row.name}>
                      <td className="reg-name">
                        <a href={row.href}>{row.name}</a>
                      </td>
                      <td className="reg-kind">{row.kind}</td>
                      <td className="reg-state">
                        <span className="dot" aria-hidden="true" />
                        {row.state}
                      </td>
                      <td className="reg-meta">{row.meta}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <div className="wrap facts-wrap">
            <dl className="facts">
              {facts.map((f) => (
                <div className="fact" key={f.label}>
                  <dt>{f.label}</dt>
                  <dd>{f.value}</dd>
                </div>
              ))}
            </dl>
          </div>
        </section>

        <section id="systemes" className="section" aria-labelledby="systemes-title">
          <div className="wrap">
            <header className="section-head" data-reveal>
              <p className="label">01 — Systèmes</p>
              <h2 id="systemes-title">Quatre systèmes, quatre problèmes réglés.</h2>
              <p className="section-intro">
                Pas de maquettes : des choses qui tournent, qu’on peut ouvrir ou voir en démo.
              </p>
            </header>

            <ul className="systems">
              {systems.map((s, i) => (
                <li className="system" key={s.id} data-reveal>
                  <span className="system-num" aria-hidden="true">
                    {String(i + 1).padStart(2, '0')}
                  </span>
                  <div className="system-body">
                    <div className="system-title-row">
                      <h3>{s.name}</h3>
                      <span className="system-kind">{s.kind}</span>
                    </div>
                    <p className="system-text">{s.body}</p>
                    <p className="system-tech">{s.tech.join(' · ')}</p>
                    <a
                      className="system-link"
                      href={s.href}
                      target={s.href.startsWith('http') ? '_blank' : undefined}
                      rel={s.href.startsWith('http') ? 'noopener' : undefined}
                    >
                      {s.linkLabel} <span aria-hidden="true">↗</span>
                    </a>
                  </div>
                </li>
              ))}
            </ul>
          </div>
        </section>

        <section id="exemple" className="section section-alt" aria-labelledby="exemple-title">
          <div className="wrap">
            <header className="section-head" data-reveal>
              <p className="label">02 — Exemple</p>
              <h2 id="exemple-title">Une demande de devis arrive. Quatre étapes, zéro recopie.</h2>
            </header>

            <ol className="flow">
              {steps.map((s, i) => (
                <li className="flow-step" key={s.title} data-reveal>
                  <span className="flow-num" aria-hidden="true">
                    {String(i + 1).padStart(2, '0')}
                  </span>
                  <h3>{s.title}</h3>
                  <p>{s.body}</p>
                  <p className="artifact">{s.artifact}</p>
                </li>
              ))}
            </ol>

            <p className="section-note" data-reveal>
              Chaque étape est testée sur des cas normaux et des cas d’erreur avant la mise en
              service. Les envois restent validés par un humain.
            </p>
          </div>
        </section>

        <section id="methode" className="section" aria-labelledby="methode-title">
          <div className="wrap">
            <header className="section-head" data-reveal>
              <p className="label">03 — Méthode</p>
              <h2 id="methode-title">Du problème à une solution utilisable.</h2>
            </header>

            <ol className="method">
              {method.map((m, i) => (
                <li className="method-step" key={m.title} data-reveal>
                  <span className="method-num" aria-hidden="true">
                    {String(i + 1).padStart(2, '0')}
                  </span>
                  <h3>{m.title}</h3>
                  <p>{m.body}</p>
                </li>
              ))}
            </ol>

            <div className="method-cta" data-reveal>
              <a className="btn" href="#contact">Demander un pilote</a>
            </div>
          </div>
        </section>

        <section id="outils" className="section section-alt" aria-labelledby="outils-title">
          <div className="wrap">
            <header className="section-head" data-reveal>
              <p className="label">04 — Outils</p>
              <h2 id="outils-title">Ce avec quoi je travaille.</h2>
            </header>

            <dl className="tools">
              {tools.map((t) => (
                <div className="tool-row" key={t.group} data-reveal>
                  <dt>{t.group}</dt>
                  <dd>{t.items.join(' · ')}</dd>
                </div>
              ))}
            </dl>
          </div>
        </section>

        <section id="apropos" className="section" aria-labelledby="apropos-title">
          <div className="wrap about">
            <header className="section-head about-head" data-reveal>
              <p className="label">05 — À propos</p>
              <h2 id="apropos-title">Gabin.</h2>
            </header>
            <p className="about-text" data-reveal>
              Je code et je mets des choses en ligne. J’ai monté Orvyn avec Gauthier, qui
              s’occupe de la vente et du marketing, et Erwan, au développement. Le reste du temps,
              je construis les outils qui font tourner l’activité : Seek, Orbit, Agency Operator.
              J’écris ce que je construis, y compris quand ça ne marche pas.
            </p>
          </div>
        </section>

        <section id="contact" className="contact" aria-labelledby="contact-title">
          <div className="wrap">
            <p className="kicker" data-reveal>
              <span className="dot" aria-hidden="true" />
              06 — Contact
            </p>
            <h2 id="contact-title" data-reveal>
              Décrivez la tâche qui vous prend du temps.
            </h2>
            <p className="contact-intro" data-reveal>
              Trois lignes suffisent : ce que vous faites aujourd’hui à la main, à quelle
              fréquence, et ce que vous aimeriez ne plus avoir à faire.
            </p>
            <p className="contact-mail" data-reveal>
              <a
                href={`mailto:${EMAIL}?subject=Automatisation%20%E2%80%94%20demande%20de%20pilote`}
              >
                {EMAIL}
              </a>
            </p>
            <ul className="contact-links" data-reveal>
              <li>
                <a href="https://www.instagram.com/orvyn_off/" target="_blank" rel="noopener">
                  Instagram ↗
                </a>
              </li>
              <li>
                <a href="https://github.com/retr0-dedsec2" target="_blank" rel="noopener">
                  GitHub ↗
                </a>
              </li>
              <li>
                <a href="https://x.com/Gabin53428403" target="_blank" rel="noopener">
                  X ↗
                </a>
              </li>
            </ul>
          </div>
        </section>
      </main>

      <footer className="site-foot">
        <div className="wrap site-foot-inner">
          <p>GABIN — PORTFOLIO 2026</p>
          <p>Fait à la main. Aucun template.</p>
          <p>
            <a href="#main">Retour en haut ↑</a>
          </p>
        </div>
      </footer>
    </>
  );
}
