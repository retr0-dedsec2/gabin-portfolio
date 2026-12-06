# Cours — Agence IA : vendre et livrer des solutions IA aux PME

**Parcours de formation pour ton associé.** 17 modules · environ 29 h · 6 semaines à 5 h/semaine.
Source : la carte [« Les 50 solutions IA à vendre aux entreprises en 2026 »](https://claude.ai/artifact/PwN3KpheqWfwWe2Cmi1Zzv) (Wolph) + les règles de fonctionnement d'Agency Operator (docs 01 à 12).

---

## Règles d'or (à lire avant le module 1)

1. **Rien n'est envoyé, publié, payé ou signé sans accord explicite de Gabin.** Le cours prépare des brouillons, il n'autorise pas l'action.
2. **Aucun chiffre de gain non mesuré.** Les prix de la carte sont des exemples de marché, pas tes résultats.
3. **L'humain décide.** Une IA prépare, trie, rédige, résume ; elle n'envoie pas, ne signe pas, ne prend pas de décision juridique.
4. **Une preuve par module.** Un module est validé quand le livrable existe et peut être montré — pas quand on a « compris ».
5. **Faits, hypothèses, conclusions séparés.** Dans chaque compte rendu, on distingue ce qui a été dit, ce qu'on suppose, ce qu'on en déduit.
6. **Un seul pôle à la fois.** Une nouvelle idée s'évalue sans lâcher le pôle en cours.

---

## Démarrage en 10 minutes

Ne lis pas les 17 modules d'un coup. Fais exactement ça :

1. **Ouvre le kit** plus bas et copie le modèle **M01**. Remplis-le pour un seul pôle (Acquisition si tu suis le lien fourni).
2. **Cherche 3 entreprises** et remplis le modèle **M02** avec une URL publique par ligne.
3. **Écris un message** avec le modèle **M04**. Ne l'envoie pas : soumets-le à Gabin.
4. **Coche M01, M02 et M04** dans `index.html`. Tu viens de débloquer ton premier badge.

Kit prêt à l'emploi avec les prompts à copier et le choix de l'outil gratuit : [`DEMARRAGE-10-min.md`](DEMARRAGE-10-min.md).

Si tu as 10 minutes de plus, fais le modèle **M05** avec un camarade qui joue le dirigeant.

**Règle des 3 lignes** : dans chaque exercice, écris 1) ce que tu as vu, 2) la URL ou la date qui le prouve, 3) ce que tu fais ensuite. Si une ligne manque, ce n'est pas une preuve.

### Progression visible

Dans `index.html`, chaque module validé donne **10 points**, fait avancer la barre et peut débloquer un badge : 1, 3, 6, 9, 12, 15 et 17 modules. Une fenêtre dit ce que tu viens de produire ; des confettis apparaissent quand tu débloques un badge. La « série » compte le plus long enchaînement de modules validés. Les points ne récompensent que des preuves : jamais une lecture, une promesse ou un message envoyé.

### Boîte à outils — zéro euro

Aucun abonnement n'est nécessaire pour faire les exercices. Limites relevées sur les pages officielles le **29/11/2026** ; elles changent, donc vérifier le jour J avant de compter dessus.

| Outil gratuit | Ce qu'il fait dans le cours | Limite à connaître |
|---|---|---|
| [ChatGPT — plan Free](https://openai.com/chatgpt/pricing/) | Rédiger les fiches, messages, comptes rendus, scripts et pages de vente (M01, M04, M05, M12, M14). | Chats texte illimités sous garde-fous ; messages avec fichiers, images, voix, deep research et mémoire limités. |
| [Claude — plan Free](https://claude.com/pricing) | Raisonner sur un dossier long, créer des fichiers et des artifacts, relire une proposition (M07, M08, M15, M17). | 0 €, mais usage limité toutes les 5 heures et par semaine ; recherche web et création de fichiers incluses. |
| [Gemini](https://ai.google.dev/gemini-api/docs/rate-limits) | Retrouver des signaux publics et vérifier des URL (M02, M03, M13). Appli pour écrire, AI Studio pour automatiser. | Palier gratuit de l'API avec limites RPM / TPM / RPD par projet ; les voir dans AI Studio. Vérifier chaque source à la main. |
| [Mistral — Vibe gratuit](https://mistral.ai/pricing/) | Chat, recherche web, transcription de voice note, images et codage (M05, M12, M10, M11). | Messages, recherches, sessions de code et générations d'images limités sur le plan gratuit. |
| [Ollama en local](https://ollama.com/) | Traiter un document confidentiel sans l'envoyer à un service en ligne (M15, M17). | Modèles ouverts à télécharger ; le site indique que les prompts ne sont pas stockés ni utilisés pour l'entraînement. Demande une machine assez puissante. |
| [Perplexity — Standard gratuit](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you) | Retrouver des sources publiques avec leurs liens (M02, M03, M13). | Recherches de base « pratiquement illimitées », recherches Pro très limitées, uploads de fichiers limités, pas de modèles avancés ni de génération d'images. |

**Choix rapide** : rédaction → ChatGPT ou Claude ; sources publiques → Gemini, Perplexity ou Mistral ; voice note → Mistral ; document sensible → Ollama en local. Si le quota tombe, on change d'outil, on n'achète rien.

**Règle zéro euro** : gratuit ne veut pas dire autorisé. Pas de donnée client réelle sans accord de Gabin, pas de clé API à coller dans le cours, pas de connexion à une boîte mail sans accord, et toute sortie reste un brouillon relu par un humain.

---

## Kit pratique — 17 modèles à copier

Chaque modèle est un point de départ. Remplace les crochets, garde la structure, supprime ce que tu ne peux pas prouver.

### M01 — Fiche pôle (une page)

```
Pôle : [Acquisition]
Solution : [Traitement des réponses]
Signal public : [« Nous répondons sous 24 h » — /contact, vu le 12/11/2026]
Taille observée : [8 personnes — page équipe]
Douleur citée : [3 avis clients mentionnent le délai de réponse]
Preuve : [URL + date de la capture d'écran]
Décision : un seul pôle, une seule solution.
```

### M02 — Grille A (avant contact, /10) et grille B (après entretien)

```
Grille A : activité métier claire 0-3 | effectif 2-15 = 2 | projet/annonce récent 0-2
          | onboarding visible 0-1 | contact nominatif 0-1 | proximité 0-1
Total /10 → contacter si ≥ 6.
Exemple : 3 + 2 + 2 + 0 + 1 + 1 = 9 → contactable.

Grille B — les 7 questions, mot pour mot :
Q1 Combien de projets par mois ?
Q2 Combien de temps passez-vous sur les tâches répétitives ?
Q3 Quel problème citez-vous spontanément ? (ne jamais suggérer)
Q4 Que faites-vous aujourd'hui à la place ?
Q5 Racontez-moi le dernier projet concret.
Q6 Qui décide et où est le budget ?
Q7 Autorisez-vous un essai sur 2 ou 3 vrais dossiers ?
Démo = Q1 + Q2 + Q3 + Q5. Pilote = les 7.
```

### M03 — Tableau de prospects

```
prospect | URL publique | signal observé | date | score A | contact | statut
Studio Radio | /equipe | 6 personnes, annonce datée du 12/11 | 12/11 | 9 | marie@... | à contacter
```
Dix lignes maximum par jour. Aucune ligne sans URL. Aucun envoi pendant l'exercice.

### M04 — Premier message et relance

```
Objet : [signal observé] chez [Entreprise]

Bonjour [Prénom],

J'ai vu [signal précis] sur [URL de la page].

Vous arrive-t-il de [problème métier, en une phrase] ?

Je prépare une petite démo sur un dossier fictif, sans rien installer chez vous.
Si ça ne vous dit rien, dites-le, je m'arrête là.

[Prénom Nom] · [cabinet] · [téléphone]

--- Relance unique, J+4 ou J+5 ouvrés, dans le même fil ---
Bonjour [Prénom], je fais remonter ce message. Toujours d'actualité ?
Sinon je m'arrête. Bonne journée.
```
Interdit : faux `Re:`, « nos clients gagnent 10 h », « urgent », produit présenté comme existant s'il ne l'est pas.

### M05 — Compte rendu d'entretien

```
Date : [..] · Durée : [15 min] · Participants : [..]
FAITS DITS (citations)
1. « [citation exacte] » — [qui, quand]
2. « [citation exacte] » — [qui, quand]
3. [fait daté ou chiffré]
HYPOTHÈSES (à vérifier)
- [ce qu'on suppose, jamais présenté comme un fait]
CONCLUSIONS (décision de l'agence)
- [prochaine étape + date]
Q1 à Q7 : [oui / non / inconnu, un par ligne]
Demande de recommandation : [nom] — [accepté / pas demandé]
```

### M06 — Livrable de démonstration

```
Dossier : [3 e-mails + 1 pièce jointe, fournis par l'agence]
État de préparation : tableau [expéditeur | date | action | manquant | ID source]
Résumé du matin : 5 lignes, blocages en premier
Brouillons : 3, non envoyés, ton calibré sur 3 e-mails existants
Incertains signalés : [ligne, raison]
Retour demandé en 5 questions : clarté / exactitude / ton / manquants / utilité
```
Zéro envoi. Zéro mot de passe. Accès limité au dossier convenu.

### M07 — Proposition de pilote

```
Objet : Pilote de mesure — [Entreprise]

Vous m'avez dit : (1) « [citation] » (2) « [citation] » (3) « [citation] ».

Ce que je propose : 14 jours, 2 ou 3 vrais dossiers traités avec vous.
Livrés : [état de préparation + résumé + brouillons].
Non inclus : envoi à vos clients, production, accès à d'autres dossiers.
Prix : 149 €, déduit du premier mois si on continue — hypothèse à valider.
On mesure : temps avant / temps pendant / erreurs / temps de surveillance.
⚖️ Cadre légal, RGPD art. 28 et signature validés par [responsable].
Démarrage après acceptation écrite et paiement reçu, le [date].
```

### M08 — Prompt en cinq parties

```
Tu es [rôle]. Contexte : [2 lignes].
Données source : [texte entre <source>...</source>].
Format de sortie : Markdown, champs exacts : expediteur | date | action | manquant | source.
Règles : ne rien inventer. Écrire "inconnu" si absent. Citer l'ID du message pour chaque champ.
Exemple : [1 cas concret avec sa sortie attendue].
```
Tester trois cas : normal, incomplet, contradictoire. Noter la v1, puis écrire la v2.

### M09 — Résumé du matin

```
BLOCAGES (2)
- [Devis client X attendu depuis le 24/11 — relance proposée le 02/12]
À TRAITER (3) — [objet | expéditeur | échéance]
EN ATTENTE (4) — [objet | chez qui | depuis quand]
À VÉRIFIER (1) — [pourquoi]
MANQUANTS — [élément | destinataire | date de relance]
```
Piège à repérer : « le client a promis le 12 » n'est pas « j'ai reçu un e-mail le 12 ». Vérifier date + expéditeur.

### M10 — Ligne de CRM

```
id | entreprise | statut | preuve (type + identifiant + date) | URL source | prochaine action
C07 | Studio Radio | démo | compte rendu 18/11 | /equipe | envoyer la démo le 02/12
```
Refus : `pilote_paye` sans reçu de paiement. Lire `crm/suppression.csv` avant tout envoi.

### M11 — Schéma de flux

```
Déclencheur : nouveau fichier dans /a_trier  (1)
→ Lecture et extraction  (2)
→ Contrôle des champs manquants  (3)
→ Brouillon de mise à jour  (4)
→ ⛔ VALIDATION HUMAINE  (5)
→ Écriture CRM  (6)
Journal par exécution : entrée | sortie | erreur | secondes
```
Cinq tests : trois normaux, un fichier vide, un champ contradictoire.

### M12 — Script de standard entrant

```
« Bonjour, vous êtes bien chez [Entreprise]. Cet appel peut être enregistré
pour traiter votre demande ; dites-moi si vous préférez ne pas l'être.
Je suis [Prénom], je note votre demande. Votre nom et le motif de votre appel ?
[Qualification : client existant / nouveau / autre]
Je vous transmets à [service], ou [personne] vous rappelle avant [heure]. Merci. »
```
Sortie polie toujours. Prospection vocale sortante = humain, jamais automatisée.

### M13 — Fiche enrichie et segments

```
entreprise | activité | effectif | signal visible | URL | date | segment
Segment A : 2-5 personnes + signal de croissance
Segment B : 6-15 personnes + projet récent
Segment C : artisan, pas de site
Message = 1 observation locale + 1 seule demande.
```
Trente fiches propres valent mieux que 300 fiches approximatives.

### M14 — Page de vente en six lignes

```
[Problème observé, citation du module 5]
[Conséquence concrète, chiffrée par le client — pas par nous]
[Ce qu'on fait en 14 jours, en une phrase]
[Preuve mesurée : 2 projets, fourchette, limites]
[Prix et ce qui est inclus]
[Prochaine étape : un échange de 15 minutes]
```
Interdit : « ce n'est pas X, c'est Y » et « plus de X, plus de Y, plus de Z ».

### M15 — Chiffrage et relecture

```
Dossier reçu le [date]
Compris : [3 lignes maximum]
Manquants : [4 lignes maximum]
Hypothèses écrites : [2 lignes]
Fourchette : [X € - Y €] — à valider par le responsable légal
⚖️ Signature : un parent est le prestataire (Gabin est mineur).
Échéance et TVA : à confirmer, jamais à deviner.
```

### M16 — Relevé de temps

```
projet | T_agence avant | T_agence pendant | T_operator | erreurs | relances | retardifs
P1 | 180 min | 75 min | 40 min | 1 | 2 | 0
Gain = avant − pendant = 105 min. Coût réel = T_operator = 40 min.
Limites : 2 projets, comparaison rétrospective, effet attention du pilote.
Pas d'extrapolation « heures par mois ».
```
Si `T_operator` dépasse le gain, le travail a été déplacé, pas réduit.

### M17 — Checklist de conformité

```
□ Accès limité au dossier convenu, rien de plus
□ Aucun mot de passe demandé ni conservé
□ Outil d'IA et localisation des données écrits dans la proposition
□ Accord de sous-traitance RGPD art. 28 joint
□ Droits minimaux et journal des accès
□ Suppression ou restitution confirmée par écrit
□ Liste de suppression lue avant tout envoi
□ ⚖️ Qui signe ? Qui facture ? Qui valide le RGPD ? Qui valide l'envoi ?
```

---

## Pourquoi ces 17 modules

La carte recense **50 solutions IA** dans **8 pôles** d'entreprise. Chaque solution demande un ensemble de compétences plus petit qu'on ne le croit : savoir chercher, qualifier, écrire, écouter, prompter, traiter des données, tenir un CRM, mesurer. Les 17 modules ci-dessous couvrent toutes les solutions de la carte ; l'index en fin de cours indique quels modules activent chaque solution.

Trois exemples chiffrés de la carte (références de prix, **pas des ventes de l'agence**) :

| Cas | Solution | Prix indicatifs |
|---|---|---|
| Distributeur de matériel radio, 6 personnes, 3 sites | Assistant e-mail : tri, résumé du matin, brouillons au ton de l'entreprise, zéro envoi auto | 3 000 € socle · 1 500 € assistant · 290 €/mois |
| Entreprise générale du bâtiment, Paris | Assistant de chiffrage : dossier de consultation → estimation, 10-15 j → moins de 48 h | 13 500 € mise en place · 440 €/mois |
| Menuiserie sur mesure, ~10 dossiers/mois | Fiche de mesurage, brief atelier, planning, mémoire de l'atelier | 4 789 € mise en place · 21 à 37 h récupérées/mois |

**Le piège à éviter** : vouloir vendre les 50 solutions. Le cours vise une seule chose — choisir **un pôle**, une solution, et la vendre à un dirigeant qui ne connaît rien à l'IA.

---

## Programme

| # | Compétence | Bloc | Durée | Niveau | Preuve attendue |
|---|---|---|---|---|---|
| M01 | Lire la carte et choisir son pôle | Repères | 45 min | Débutant | Fiche pôle d'une page |
| M02 | Qualifier un prospect | Vendre | 1 h | Débutant | 3 prospects scorés avec preuves |
| M03 | Prospection respectueuse et fichier de prospects | Vendre | 1 h 30 | Débutant | 10 prospects + sources publiques |
| M04 | Premier message et relance unique | Vendre | 1 h 30 | Débutant | 2 messages + 1 relance approuvés |
| M05 | Entretien de découverte et compte rendu | Vendre | 1 h 30 | Débutant | 1 compte rendu de faits |
| M06 | Démonstration supervisée sur vraies données | Vendre | 2 h | Intermédiaire | 1 démo + retour écrit |
| M07 | Proposition et pilote payé | Vendre | 2 h | Intermédiaire | 1 proposition personnalisée |
| M08 | Prompting et sorties structurées | Construire | 2 h | Débutant | 3 prompts versionnés et testés |
| M09 | E-mails et agenda : trier, résumer, brouillonner | Construire | 2 h | Intermédiaire | 20 e-mails traités, 0 envoi |
| M10 | CRM et traçabilité des preuves | Construire | 1 h 30 | Débutant | 5 fiches mises à jour |
| M11 | Automatisation simple avec garde-fous | Construire | 2 h | Intermédiaire | 1 flux avec validation humaine |
| M12 | Téléphone et voice agent | Construire | 2 h | Avancé | 1 script + 1 test enregistré |
| M13 | Enrichissement, segmentation, personnalisation | Construire | 2 h | Intermédiaire | 30 fiches + 3 segments |
| M14 | Contenu, SEO et copywriting de vente | Construire | 2 h | Intermédiaire | 1 contenu + 1 page de vente |
| M15 | Chiffrage, contrats et factures | Construire | 2 h | Avancé | 1 chiffrage sur dossier réel |
| M16 | Mesure d'impact et clôture du pilote | Livrer | 2 h | Intermédiaire | 1 bilan avec fourchettes et limites |
| M17 | RGPD, sécurité et cadre légal | Livrer | 1 h 30 | Obligatoire | 1 checklist de conformité remplie |

*17 modules = 17 compétences : M01 ouvre le parcours, M17 pose les garde-fous obligatoires.*

---

# Bloc REPÈRES

## M01 — Lire la carte et choisir son pôle · 45 min

**Objectif observable** : expliquer la différence entre une solution IA et une tâche qui reste humaine, puis justifier le choix d'un seul pôle.

**À apprendre**
- Les 8 pôles : direction générale, marketing, acquisition, vente, production, RH, finance, juridique.
- Les 50 solutions comptées par pôle ; les cases « humain » de la carte ne sont **pas** des solutions IA (tournage, mise en ligne, relation presse, livraison, décision juridique, management, relations clients, prospection vocale sortante).
- Le critère de choix d'un pôle : volume répétitif, douleur citée par le dirigeant, accès aux données, prix observable.
- Le ICP d'Agency Operator : 2 à 15 personnes, ≥ 2 nouveaux projets/mois, Google Workspace ou Microsoft 365, France.

**Exercice** : choisis un pôle et une solution. Écris une page : « Pourquoi ce pôle, pour cette taille d'entreprise, avec quel signal visible sur leur site ».

**Preuve de réussite**
- [ ] La page nomme un pôle, une solution et un signal public vérifiable.
- [ ] Aucune autre solution n'est proposée dans la page.
- [ ] Gabin a validé le choix.

**Règle de la maison** : un pôle à la fois. Une nouvelle idée s'évalue sans lâcher celui en cours.

---

# Bloc VENDRE

## M02 — Qualifier un prospect · 1 h

**Objectif observable** : dire « contactable », « démo » ou « pilote » avec une preuve à l'appui, jamais sur une impression.

**À apprendre**
- Grille A (avant contact, /10) : activité 0-3, taille 0-2, activité récente 0-2, onboarding visible 0-1, contact nominatif 0-1, proximité 0-1. Contacter si ≥ 6.
- Exclusions automatiques : freelance seul, > 30 personnes, pure SEO/publicité, éditeur d'outils IA, présence dans `crm/suppression.csv`, pas d'e-mail pro public.
- Grille B (après entretien) : Q1 volume, Q2 temps perdu, Q3 problème cité spontanément, Q4 contournement insuffisant, Q5 exemple récent, Q6 décideur/budget, Q7 essai sur vraies données.
- Qualifié démo = Q1+Q2+Q3+Q5. Qualifié pilote = les 7. Signal fort = paiement ou date fixée.

**Exercice** : score 3 entreprises avec la grille A. Pour chacune, copie l'URL qui prouve chaque point.

**Preuve de réussite**
- [ ] 3 lignes dans le CRM avec score, source et statut.
- [ ] Au moins une exclusion justifiée (on apprend aussi d'un « non »).
- [ ] Aucune phrase du type « ça pourrait servir » comptée comme intérêt.

**Solutions activées** : Fichier de prospects, Segmentation, Prise de rendez-vous.

---

## M03 — Prospection respectueuse et fichier de prospects · 1 h 30

**Objectif observable** : construire une liste de 10 prospects à partir de sources publiques, sans scraping agressif ni achat de liste.

**À apprendre**
- Sources : site de l'entreprise, page équipe, portfolio daté, annonces d'emploi, LinkedIn public, recommandations.
- Signaux positifs : portfolio récent, page méthode, offres packagées, questionnaire client, recrutement de chef de projet.
- Règles d'envoi : mardi-jeudi 8h30-10h Paris, 15 messages/jour max, une seule relance à J+4 ou J+5 ouvrés, dans le même fil, mention de la source et possibilité de refuser.
- Opposition = arrêt immédiat + inscription dans `crm/suppression.csv`.

**Exercice** : remplir un tableau `prospect | source URL | signal | score A | contact | statut`.

**Preuve de réussite**
- [ ] 10 prospects, chacun avec une URL publique.
- [ ] Aucun prospect de la liste de suppression.
- [ ] Aucun message envoyé : la liste s'arrête avant l'envoi.

**Solutions activées** : Fichier de prospects, Veille des pubs concurrentes, Tendances et mots-clés, Repérage des médias, Recherche de candidats.

---

## M04 — Premier message et relance unique · 1 h 30

**Objectif observable** : écrire un message qui demande un échange, pas un achat, et qui reste vrai même si le produit n'existe pas encore.

**À apprendre**
- Structure : source précise → observation → question courte → possibilité de refuser → signature complète.
- Transparence : si l'outil n'existe pas, le dire. Pas de faux `Re:`, pas d'urgence artificielle, pas de « nos clients ».
- Relance unique, 4-5 jours ouvrés après, dans le même fil. Ensuite on s'arrête.
- Réponses types : positif → créneaux ; « c'est quoi votre outil ? » → transparence ; renvoi → demande d'autorisation ; refus → remerciement ; opposition → arrêt + suppression.
- Ton dirigeant : phrases courtes, mot-clé métier avant le mot « IA ».

**Exercice** : écrire 2 premiers messages différents (un pôle chacun) + leur relance. Les soumettre à Gabin sans envoyer.

**Preuve de réussite**
- [ ] Chaque message contient la source et une option de refus.
- [ ] Aucun chiffre de gain, aucun faux `Re:`, aucune urgence.
- [ ] Validation écrite de Gabin sur le texte exact et le destinataire.

**Solutions activées** : Prise de rendez-vous, Relances avant le rendez-vous, Relances commerciales, Messages personnalisés à grande échelle, Copywriting des pages de vente.

---

## M05 — Entretien de découverte et compte rendu · 1 h 30

**Objectif observable** : mener 15 minutes d'échange et produire un compte rendu fait de citations, pas d'interprétations.

**À apprendre**
- Poser Q1 à Q7 sans suggérer la réponse ; laisser le dirigeant citer le problème **avant** nous (Q3).
- Faire raconter le dernier projet concret (Q5) et le contournement actuel (Q4).
- Demander qui décide et où est le budget (Q6), puis l'autorisation d'essayer sur de vraies données (Q7).
- Séparer dans le compte rendu : faits déclarés / hypothèses / conclusions.
- Demander une recommandation nommée à la fin, seulement si l'échange a été utile.

**Exercice** : jouer l'entretien à deux, avec la grille 03-guide-entretien.md ouverte. Écrire le compte rendu dans les 30 minutes qui suivent.

**Preuve de réussite**
- [ ] Le compte rendu contient au moins 3 faits datés ou chiffrés et 2 citations.
- [ ] Q1 à Q7 cochés avec « oui / non / inconnu ».
- [ ] Aucune promesse de résultat dans le compte rendu.

**Solutions activées** : Préparation du rendez-vous, Compte rendu dans le CRM, Récapitulatif au client, Préparation des entretiens, Compte rendu des entretiens, Onboarding et appel de lancement.

---

## M06 — Démonstration supervisée sur vraies données · 2 h

**Objectif observable** : remettre un livrable qui traite un vrai cas du prospect, avec ses données autorisées, et récupérer un retour écrit.

**À apprendre**
- Choisir 1 cas récent, 1 flux court, 3 à 5 étapes maximum.
- Construire le prototype minimal : un état de préparation, un résumé, des brouillons. Pas de production de site, pas de rédaction client.
- Montrer la source de chaque information ; signaler ce qui est incertain.
- Garde-fou : aucun message envoyé au client de l'agence sans validation ; aucun mot de passe demandé ; accès limité à un dossier dédié.
- Le démon sert à **mesurer**, pas à garantir.

**Exercice** : sur un dossier fictif puis sur un dossier autorisé, produire l'état de préparation et 3 brouillons. Demander un retour écrit en 5 questions.

**Preuve de réussite**
- [ ] Démo remise et retour écrit du prospect.
- [ ] Chaque information affichée a sa source.
- [ ] Zéro envoi automatique, zéro accès hors dossier convenu.

**Solutions activées** : Cockpit du dirigeant, Assistant e-mail et agenda, Analyse du cahier des charges, Outils métier sur mesure.

---

## M07 — Proposition et pilote payé · 2 h

**Objectif observable** : transformer un compte rendu en proposition personnalisée, puis obtenir une acceptation écrite et un paiement.

**À apprendre**
- Les 3 faits de la proposition viennent du compte rendu, jamais d'une supposition.
- Objectif explicite : mesurer sur 2 ou 3 vrais projets pendant 14 jours.
- Inclus / non inclus : cadrer sec. Pas de contact client direct, pas de production, pas d'accès élargi.
- Prix : 149 € est une **hypothèse à tester**, pas un prix validé. Le prix est déduit du premier mois si l'agence continue.
- Blocants avant démarrage : qualification pilote complète, cadre légal validé, accord de sous-traitance RGPD, acceptation écrite, **paiement reçu**.
- Statut CRM : `pilote_paye` seulement quand le reçu de paiement existe.

**Exercice** : remplir le modèle 09 pour l'agence du module 5, avec ses faits à elle. Faire relire par Gabin et par le responsable légal.

**Preuve de réussite**
- [ ] Proposition avec 3 faits sourcés du compte rendu.
- [ ] Aucun chiffre de gain promis.
- [ ] Sections ⚖️ validées avant tout envoi.

**Solutions activées** : Assistant de chiffrage, Contrats et factures, Signature électronique, Suivi et fidélisation.

---

# Bloc CONSTRUIRE

## M08 — Prompting et sorties structurées · 2 h

**Objectif observable** : obtenir d'un modèle une sortie prévisible, vérifiable et réutilisable par un script ou un humain.

**À apprendre**
- Rôle + contexte + données + contrainte de format + exemple. Toujours les cinq.
- Demander du Markdown ou du JSON avec un schéma ; refuser les champs inventés (`null` ou « inconnu » à la place).
- Demander la source de chaque affirmation : « citeline » ou identifiant de message.
- Versionner les prompts : `v1`, `v2`, avec la date et le changement testé.
- Tester sur 3 cas : normal, incomplet, piège (information contradictoire).
- Un prompt n'est jamais une preuve : lire la sortie avant de l'utiliser.

**Exercice** : écrire le prompt d'extraction d'un e-mail de projet, le tester sur 3 cas, noter les erreurs, écrire la v2.

**Preuve de réussite**
- [ ] 3 prompts versionnés avec leurs 3 cas de test.
- [ ] Aucun champ inventé dans les sorties.
- [ ] Un exemple d'erreur corrigée documenté.

**Solutions activées** : presque toutes — c'est la brique commune. En priorité : Assistant e-mail et agenda, Traitement des réponses, Préparation du rendez-vous, Analyse des CV, Production de contenu à la marque.

---

## M09 — E-mails et agenda : trier, résumer, brouillonner · 2 h

**Objectif observable** : traiter une boîte de 20 e-mails sans rien envoyer et sans perdre l'origine d'une information.

**À apprendre**
- Tri : à traiter / en attente client / à vérifier / hors sujet.
- Résumé du matin : 5 lignes maximum, avec les blocages en premier.
- Brouillons au ton de l'entreprise : repérer le ton sur 3 e-mails existants avant d'écrire.
- Règle absolue : zéro envoi automatique. Le brouillon part à l'agence, qui valide ou modifie.
- Confondre « reçu » et « promis » est l'erreur la plus coûteuse : vérifier la date et l'expéditeur.

**Exercice** : traiter 20 e-mails fictifs. Produire le résumé du matin + 3 brouillons + la liste des éléments manquants.

**Preuve de réussite**
- [ ] 20 e-mails classés, 0 message envoyé.
- [ ] Chaque élément « manquant » a un destinataire et une date de relance proposée.
- [ ] 0 erreur de « reçu » sur les cas pièges.

**Solutions activées** : Assistant e-mail et agenda, Traitement des réponses, Récapitulatif au client, Points d'avancement au client, Factures et relances, Échanges avec le comptable, Réclamations et litiges.

---

## M10 — CRM et traçabilité des preuves · 1 h 30

**Objectif observable** : retrouver, pour chaque décision commerciale, la preuve qui la justifie.

**À apprendre**
- Les statuts de l'entonnoir : contacts délivrés → réponses humaines → entretiens → problème confirmé → démos → pilotes proposés → pilotes payés.
- Définitions strictes : une réponse automatique n'est pas une réponse humaine ; un « super idée » n'est pas un pilote proposé ; sans reçu, pas de pilote payé.
- Chaque ligne du CRM porte : source, date, identifiant du message, prochaine action.
- `crm/suppression.csv` est lu **avant** tout envoi.
- Un tableau simple suffit ; l'outil ne remplace pas la discipline.

**Exercice** : mettre à jour 5 fiches prospect avec statut, preuve et prochaine action. Simuler un passage de `pilote_propose` à `pilote_paye` sans reçu : refuser.

**Preuve de réussite**
- [ ] 5 fiches complètes avec identifiant de preuve.
- [ ] Aucun statut avancé sans sa preuve.
- [ ] Liste de suppression consultée et documentée.

**Solutions activées** : Analyse et mise à jour du CRM, Compte rendu dans le CRM, Cockpit du dirigeant, Suivi des comptes, Archivage, Suivi budgétaire, Synthèse des litiges du trimestre.

---

## M11 — Automatisation simple avec garde-fous · 2 h

**Objectif observable** : faire gagner du temps à un flux répétitif sans créer de message non contrôlé.

**À apprendre**
- Dessiner le flux avant de le coder : déclencheur → 3 à 5 étapes → sortie → point humain.
- Outils : n8n, Make, Zapier — choisir celui que le client utilise déjà, sinon rester sur un script simple.
- Journal : chaque exécution trace l'entrée, la sortie, l'erreur éventuelle et le temps passé.
- Garde-fous : validation humaine avant tout envoi, limitation du nombre de messages par jour, arrêt sur opposition, accès minimaux.
- Test sur 5 cas, dont 2 cas d'erreur. Une automatisation qui envoie tout seule est un incident, pas un gain.
- L'anti-persona (agence qui automatise déjà elle-même) est une source d'apprentissage, pas un prospect.

**Exercice** : automatiser le tri d'un dossier de projets en 4 étapes, avec une validation humaine avant la mise à jour du CRM.

**Preuve de réussite**
- [ ] Schéma du flux dessiné avant le code.
- [ ] 5 cas testés dont 2 erreurs.
- [ ] Point de validation humaine présent et documenté.

**Solutions activées** : Répartition des tâches, Planification, Outils métier sur mesure, Relances avant le rendez-vous, Relances commerciales.

---

## M12 — Téléphone et voice agent · 2 h

**Objectif observable** : distinguer ce qu'un agent vocal peut faire (standard entrant) de ce qui doit rester humain (prospection sortante).

**À apprendre**
- Standard vocal entrant : accueil, qualification basique, prise de message, transfert. Utile seulement si le volume d'appels est réel.
- Prospection vocale sortante = **humain** sur la carte. Ne pas l'automatiser.
- Consentement à l'enregistrement, mention d'enregistrement, durée de conservation, droit de suppression.
- Script court : qui, pourquoi, une question, une sortie polie.
- Analyse des appels du mois : thèmes récurrents et objections, jamais d'invention.
- La preuve dans un appel enregistré ne dispense pas du droit applicable.

**Exercice** : écrire le script d'un standard entrant et la grille de qualification téléphonique. Écouter 3 enregistrements autorisés et remplir la grille.

**Preuve de réussite**
- [ ] Script avec mention d'enregistrement et sortie polie.
- [ ] 3 appels analysés sans extrapolation.
- [ ] Aucune prospection sortante automatisée.

**Solutions activées** : Standard vocal entrant, Analyse des appels du mois, Preuve dans les appels enregistrés.

---

## M13 — Enrichissement, segmentation, personnalisation · 2 h

**Objectif observable** : passer d'une liste brute à 3 segments exploitables, avec des messages personnalisés qui ne ressemblent pas à du spam.

**À apprendre**
- Enrichir = vérifier une source publique et dater l'information. Pas deviner le chiffre d'affaires.
- Segmentation par critères observables : activité, taille, volume de projets, signal visible.
- Personnalisation : une observation locale par message, une seule demande. Si ça peut être envoyé à 500 personnes, ce n'est pas personnalisé.
- Règles d'envoi du module 3 restent intactes, quel que soit le volume.
- Qualité de fichier > quantité : 30 fiches propres valent mieux que 300 fiches approximatives.

**Exercice** : enrichir 30 fiches à partir de sources publiques, créer 3 segments, écrire 1 message par segment.

**Preuve de réussite**
- [ ] 30 fiches avec source et date.
- [ ] 3 segments avec critères explicites.
- [ ] 3 messages relus par Gabin, aucun envoyé.

**Solutions activées** : Enrichissement des fiches, Segmentation, Messages personnalisés à grande échelle, Recherche de candidats, Analyse des CV.

---

## M14 — Contenu, SEO et copywriting de vente · 2 h

**Objectif observable** : produire un contenu à la marque et une page de vente qui tiennent la route sans promesse inventée.

**À apprendre**
- Tendances et mots-clés : partir des questions réelles des dirigeants, pas d'un générateur de volume.
- Production à la marque : 3 exemples existants pour calibrer le ton, vocabulaire métier d'abord.
- Page de vente : problème observé → conséquence concrète → ce qu'on fait → preuve mesurée → prix → prochaine étape.
- Copywriting sans IA-tells : pas de « ce n'est pas X, c'est Y », pas de « plus de X, plus de Y, plus de Z ».
- Publication et analyse : mesurer ce qui amène un échange, pas les vues.
- Relation presse et tournage restent humains.

**Exercice** : écrire un article court (500 mots) sur un problème du pôle choisi, puis la page de vente du pilote.

**Preuve de réussite**
- [ ] Chaque affirmation chiffrée a une source ou est retirée.
- [ ] La page contient une limite explicite au service.
- [ ] Aucune publication sans accord de Gabin.

**Solutions activées** : Veille des pubs concurrentes, Scripts des créatives, Tendances et mots-clés, Production de contenu à la marque, Publication et analyse, Copywriting des pages de vente, Repérage des médias, Fiches de poste et annonces, Assistant interne de formation.

---

## M15 — Chiffrage, contrats et factures · 2 h

**Objectif observable** : préparer une estimation et une synthèse contractuelle que l'humain peut relire en 10 minutes.

**À apprendre**
- Assistant de chiffrage : lire le dossier de consultation, lister les éléments manquants, proposer une fourchette avec hypothèses écrites.
- Ne jamais inventer un prix manquant : le marquer « à valider ».
- Contrats : rédaction et synthèse assistées ; **décision juridique = humain**.
- Factures et relances : préparer le brouillon, validation obligatoire avant envoi.
- Signature électronique : vérifier qui signe, pour quelle entité, et qui facture (Gabin est mineur : un parent est le prestataire pour signer et encaisser).
- Échéance et TVA : à confirmer avec le responsable légal, pas à deviner.

**Exercice** : chiffrer un dossier de consultation fictif incomplet, puis une synthèse de contrat de 10 points avec les zones « à valider » surlignées.

**Preuve de réussite**
- [ ] Fourchette avec hypothèses explicites et champs non complétés assumés.
- [ ] Aucune signature ni facture émise.
- [ ] Relecture du responsable légal demandée par écrit.

**Solutions activées** : Assistant de chiffrage, Contrats et factures, Signature électronique, Rédaction et synthèse des contrats, Synthèse des litiges du trimestre.

---

# Bloc LIVRER

## M16 — Mesure d'impact et clôture du pilote · 2 h

**Objectif observable** : produire un bilan défendable, avec ses limites, et clore proprement le pilote.

**À apprendre**
- Indicateurs : T_agence, T_operator, D_pret, D_prod, N_relances, N_tardifs, Erreurs.
- Point de comparaison sur 2 projets récents : estimation rétrospective, donc biaisée — le dire.
- Calcul : temps économisé = T_agence avant − T_agence pendant. Coût réel = T_operator. Si T_operator > gain, le travail a été déplacé, pas réduit.
- Présentation projet par projet, en fourchettes. Jamais d'extrapolation « X h par mois » à partir de deux projets.
- Limites à écrire : petit échantillon, projets différents, effet attention du pilote.
- Clôture J14-J16 : bilan, décision de l'agence, suppression/restitution des données, retrait des accès, demande de recommandation, CRM à jour, apprentissages notés.
- Seuil GO : ≥ 1 pilote payé + problème confirmé chez 3 agences sur 6 + gain ≥ 1h30/projet ou démarrage avancé de 3 jours.

**Exercice** : remplir le relevé de temps sur 2 projets fictifs, calculer les écarts, rédiger la section « limites » en 5 lignes.

**Preuve de réussite**
- [ ] Bilan avec mesures projet par projet et fourchettes.
- [ ] Section limites non vide.
- [ ] Checklist de clôture complète avec preuves de suppression des accès.

**Solutions activées** : Rapport de performance, Publication et analyse, Analyse des appels du mois, Points d'avancement au client, Suivi et fidélisation, Suivi budgétaire, Synthèse des litiges du trimestre.

---

## M17 — RGPD, sécurité et cadre légal · 1 h 30 — obligatoire

**Objectif observable** : refuser une action non conforme avant qu'elle n'arrive, et nommer la personne qui signe et encaisse.

**À apprendre**
- Données : accès limité au dossier convenu, aucun mot de passe demandé ni conservé, suppression ou restitution confirmée par écrit.
- Sous-traitance RGPD (art. 28) : accord joint au pilote, finalisé avec le responsable légal.
- Outils d'IA utilisés et localisation des données : écrits précisément dans la proposition.
- Mineur : Gabin ne signe pas et n'encaisse pas ; un parent est le prestataire. À valider avec `docs/commercial/2026-11-20-cadre-legal-et-parents.md`.
- Sécurité de base : droits minimaux, journal des accès, brouillons validés, aucune donnée client dans un prompt public sans autorisation.
- Arrêt immédiat sur opposition et inscription dans la liste de suppression.

**Exercice** : remplir la checklist A du document 11 et repérer les 4 cases ⚖️. Dire pour chacune qui valide.

**Preuve de réussite**
- [ ] Checklist complétée, cases ⚖️ nommément attribuées.
- [ ] Aucun envoi, paiement ou signature réalisé pendant l'exercice.
- [ ] Validation de Gabin et du responsable légal enregistrée.

**Solutions activées** : Archivage, Preuve dans les appels enregistrés.

---

# Index des 50 solutions → modules

## Direction générale (2)
| Solution | Modules |
|---|---|
| Cockpit du dirigeant | M01, M10, M16 |
| Assistant e-mail et agenda | M08, M09 |
| *Management des équipes* | *humain* |
| *Relations clients et partenaires* | *humain* |

## Marketing (8)
| Solution | Modules |
|---|---|
| Veille des pubs concurrentes | M03, M14 |
| Scripts des créatives | M14 |
| Rapport de performance | M16 |
| Tendances et mots-clés | M03, M14 |
| Production de contenu à la marque | M08, M14 |
| Publication et analyse | M14, M16 |
| Copywriting des pages de vente | M04, M14 |
| Repérage des médias | M03, M14 |
| *Tournage* | *humain* |
| *Mise en ligne des campagnes* | *humain* |
| *Relation presse* | *humain* |

## Acquisition (7) — le pôle pointé par le lien
| Solution | Modules |
|---|---|
| Standard vocal entrant | M12 |
| Fichier de prospects | M03 |
| Enrichissement des fiches | M13 |
| Segmentation | M02, M13 |
| Messages personnalisés à grande échelle | M04, M08, M13 |
| Traitement des réponses | M08, M09 |
| Analyse et mise à jour du CRM | M10 |
| *Prospection vocale sortante* | *humain* |

## Vente (12)
| Solution | Modules |
|---|---|
| Prise de rendez-vous | M02, M04 |
| Relances avant le rendez-vous | M04, M11 |
| Préparation du rendez-vous | M05, M08 |
| Assistant de chiffrage | M07, M15 |
| Compte rendu dans le CRM | M05, M10 |
| Récapitulatif au client | M05, M09 |
| Contrats et factures | M07, M15 |
| Relances commerciales | M04, M11 |
| Signature électronique | M15, M17 |
| Onboarding et appel de lancement | M05, M16 |
| Suivi et fidélisation | M10, M16 |
| Analyse des appels du mois | M12, M16 |

## Production (5)
| Solution | Modules |
|---|---|
| Analyse du cahier des charges | M08, M15 |
| Répartition des tâches | M08, M11 |
| Planification | M11 |
| Points d'avancement au client | M09, M16 |
| Outils métier sur mesure | M06, M08, M11 |
| *Livraison* | *humain* |

## RH (7)
| Solution | Modules |
|---|---|
| Fiches de poste et annonces | M08, M14 |
| Recherche de candidats | M03, M13 |
| Analyse des CV | M08, M13 |
| Préparation des entretiens | M05 |
| Compte rendu des entretiens | M05, M10 |
| Onboarding du candidat | M16 |
| Assistant interne de formation | M08, M14 |

## Finance (5)
| Solution | Modules |
|---|---|
| Suivi des comptes | M10, M16 |
| Factures et relances | M09, M15 |
| Échanges avec le comptable | M08, M09 |
| Archivage | M10, M17 |
| Suivi budgétaire | M10, M16 |

## Juridique (4)
| Solution | Modules |
|---|---|
| Rédaction et synthèse des contrats | M15 |
| Réclamations et litiges | M08, M09 |
| Synthèse des litiges du trimestre | M10, M15, M16 |
| Preuve dans les appels enregistrés | M12, M17 |
| *Décision juridique* | *humain* |

---

# Feuille de suivi de ton associé

| Module | Fait le | Preuve (lien ou fichier) | Validé par Gabin |
|---|---|---|---|
| M01 | | | |
| M02 | | | |
| M03 | | | |
| M04 | | | |
| M05 | | | |
| M06 | | | |
| M07 | | | |
| M08 | | | |
| M09 | | | |
| M10 | | | |
| M11 | | | |
| M12 | | | |
| M13 | | | |
| M14 | | | |
| M15 | | | |
| M16 | | | |
| M17 | | | |

**Rythme suggéré** : semaine 1 = M01-M03 · semaine 2 = M04-M05 · semaine 3 = M06-M07 · semaine 4 = M08-M10 · semaine 5 = M11-M15 · semaine 6 = M16-M17 + bilan.
