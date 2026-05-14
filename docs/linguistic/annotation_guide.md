# Annotation Guide — OpenBété Corpus

**Version:** 1.0.0  
**Dialect:** Zédígbo (Gagnoa, Côte d'Ivoire)  
**Standard:** Adapted from Leipzig Glossing Rules + custom categories

---

## 1. Semantic Categories

Semantic categories reflect the **thematic domain** of each sentence. They are assigned based on the primary topic of the French source sentence.

| Label | Description | Example |
|---|---|---|
| `food_and_eating` | Consumption, ingredients, cooking | *Je mange du riz* |
| `education` | School, reading, writing, teachers | *Le professeur parle* |
| `nature_and_environment` | Weather, sky, water, flora | *Il y a de la pluie* |
| `animals` | Domestic and wild animals | *Le chat dort* |
| `home_and_village` | House, courtyard, village structures | *La cour est propre* |
| `family` | Family relationships and roles | *Sa mère lave ses habits* |
| `greetings_and_social` | Salutations, farewells, social rituals | *Bonjour (au réveil)* |
| `commerce` | Market, buying, selling, money | *La femme vend au marché* |
| `health` | Medicine, illness, body | *Le docteur aide le malade* |
| `social_roles` | Professions, community roles | *Le policier guide les gens* |
| `emotions_and_expressions` | Feelings, mental states, expression | *Elle pleure* |
| `actions_and_movement` | Motion verbs, physical actions | *Je marche vite* |
| `descriptions_and_states` | Adjective-predicate sentences | *L'eau est claire* |
| `personal_states` | Hunger, fatigue, well-being | *J'ai faim* |
| `imperatives_and_commands` | Directives, orders, requests | *Sors !* |
| `time_and_greetings` | Time references, temporal expressions | *Il fait jour* |
| `general` | Multi-domain or uncategorized | — |

---

## 2. Pragmatic Intent Labels

Intent captures the **communicative function** of the utterance.

| Label | Definition | Trigger criteria |
|---|---|---|
| `statement` | Declarative assertion of fact or state | Default for most sentences |
| `question` | Request for information | Presence of `?`, *pourquoi*, *comment*, *où* |
| `command` | Directive or imperative | Imperative morphology, exclamation |
| `greeting` | Social ritual utterance | Formulaic greetings, farewells |

---

## 3. Tense Labels

Tense assignment is based on the **French source sentence** morphology and temporal adverbs.

| Label | Description | Example |
|---|---|---|
| `present` | Default present tense | *Le chat dort* |
| `present_progressive` | Ongoing action or movement | *Nous allons au marché* |
| `past` | Perfective or past events | *Le voleur a fui* |
| `future` | Future reference | *À demain* |

**Note:** Bété tense-aspect marking differs significantly from French. The tense label reflects the French source, not necessarily a direct Bété equivalent. Full aspect annotation in Bété is planned for v2.0.

---

## 4. Difficulty Levels (CEFR-Aligned)

Difficulty is assigned heuristically based on **French sentence word count** and **syntactic complexity**.

| Level | Word count (approx.) | Description |
|---|---|---|
| `A1` | 1–4 tokens | Elementary; simple subject-verb or subject-verb-object |
| `A2` | 5–6 tokens | Basic; short sentences with common vocabulary |
| `B1` | 7–9 tokens | Intermediate; subordinate clauses, prepositional phrases |
| `B2` | 10+ tokens | Upper-intermediate; complex or compound sentences |

These levels are **indicative** and meant for pedagogical use (language learning applications).

---

## 5. Phonological Notation

Bété is a **tonal language**. The Zédígbo dialect employs at least two contrastive tones:
- **High tone** — marked with acute accent: *é*, *á*, *ó*
- **Low tone** — marked with grave accent: *è*, *à*, *ò*
- **Mid tone** — sometimes marked, sometimes unmarked
- **Falling/Rising contours** — marked with circumflex (*ô*) or caron (*ǒ*)

The corpus uses **practical orthography** following community conventions rather than strict IPA throughout, though IPA fields are provided for future completion.

Key phonological features of Zédígbo Bété:
- Phonemic nasalization on vowels: *ɔ̰*, *ɛ̰*, *ɲ*
- Labial-velar consonants common in Kru languages
- Verb-final particles (e.g. *kú*, *mí*, *kɔ*) with grammatical function

---

## 6. Glossing Conventions

For future morphological annotation, we follow adapted **Leipzig Glossing Rules** (Comrie et al., 2008).

Common abbreviations:
| Gloss | Meaning |
|---|---|
| SBJ | Subject |
| OBJ | Object |
| COP | Copula |
| NEG | Negation |
| PROG | Progressive aspect |
| PERF | Perfective aspect |
| LOC | Locative |
| PL | Plural |
| SG | Singular |
| 1SG | First person singular |
| 3SG | Third person singular |

---

## 7. Known Limitations and Future Work

- IPA transcriptions are **not yet complete** for most entries.
- English translations are **not yet complete**.
- Tense/aspect annotation reflects **French morphology**, not Bété grammar.
- Morphological segmentation of Bété tokens is **not yet performed**.
- Two duplicate entry numbers exist in the source (entries 201 and 251); both versions are retained.

---

## References

- Comrie, B., Haspelmath, M., & Bickel, B. (2008). *The Leipzig Glossing Rules.* Max Planck Institute.
- Duitsman, J. (1976). *The Dida Language.* Related Kru study.
- Ethnologue entry for Bété-Gagnoa: [https://www.ethnologue.com/language/bev](https://www.ethnologue.com/language/bev)
- Glottolog: [https://glottolog.org/resource/languoid/id/bete1252](https://glottolog.org/resource/languoid/id/bete1252)
