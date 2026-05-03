# 02 — CUDOS Walkthrough

> *Lecture commentée des dashboards Cloud Intelligence d'AWS — du **CUDOS** au **Compute Optimizer** — avec une grille FinOps actionnable.*

## 🎯 Objectif

Démontrer la capacité à **lire un dashboard FinOps complexe** et à en extraire les bons leviers d'optimisation. Chaque capture est annotée comme le ferait un consultant en mission : *où regarder en premier, pourquoi, et quelle action déclencher.*

Le walkthrough suit la boucle **FinOps Foundation** : `Inform → Optimize → Operate`.

---

## 📊 Périmètre

| Dashboard | Rôle |
|---|---|
| **CUDOS** | Vue financière transverse (CUR-based) |
| **Compute Optimizer** | Recommandations de rightsizing par service |
| **KPI Dashboard** | Indicateurs FinOps stratégiques (engagements, tagging) |

Démo publique anonymisée : [Cloud Intelligence Dashboards — AWS Workshop](https://catalog.workshops.aws/awscid/en-US)

---

## 📸 Captures annotées

### 01 — Vue exécutive CUDOS — *où va l'argent ?*

![CUDOS Executive Billing Summary](screenshots/01-cudos-executive-billing.png)

**Lecture FinOps**

- **$696K** facturés sur le mois écoulé (~$8.4M annualisé)
- Trend **−17.5%** vs mois précédent → à investiguer (rightsizing récent ? saisonnalité ? expiration de RI/SP ?)
- Concentration géographique : `us-east-1` + `eu-central-1` capturent l'essentiel du spend → première dimension de drill-down
- Le delta entre **Invoice $696K** et **Amortized $662K** reflète la part de paiements upfront (RI / Savings Plans) à amortir

**Action**
> Audit régional + par payer account pour cartographier les comptes "gros consommateurs" et qualifier les candidats au rightsizing.

---

### 02 — Compute Optimizer Summary — *où sont les économies ?*

![Compute Optimizer Cross-Service Summary](screenshots/02-compute-optimizer-summary.png)

**Lecture FinOps — vue de synthèse cross-services**

- **$1.025M / mois** d'économies potentielles identifiées par AWS Compute Optimizer
- Pareto net : **EC2 (53%) + ECS Fargate (22%) + EBS (15%) = 90%** du gisement total
- Le panneau de droite donne **9 KPI exploitables directement** comme objectifs trimestriels par service

**Surprises à challenger**

- `Lambda $9.91` + `Idle $11.68` → quasi-nuls : excellente hygiène ou zone aveugle de l'outil ?
- `Licenses $0` → pas de Windows / SQL Server détectés sur le périmètre

**Action**
> Prioriser EC2 + ECS Fargate dans le sprint d'optimisation. Construire un dashboard interne avec ces 9 KPIs comme objectifs trimestriels par BU.

---

### 03 — EC2 Rightsizing — *qualifier le gisement*

![EC2 Rightsizing Findings](screenshots/03-ec2-rightsizing-findings.png)

**Lecture FinOps**

- **10 060 ressources EC2** analysées
- Distribution `Optimized / Over-provisioned / Under-provisioned` ventilée par compte (top 50)
- `Latest Max Potential Savings` identifie le **plus gros saving single-instance** (~$150K) → cible "quick win" prioritaire
- L'évolution temporelle (`Findings by Date`) permet de **tracker la progression** du programme de rightsizing dans le temps

**Action**
> Cibler le top 10 des comptes par `Potential Savings byAccount ID` — règle empirique : **80% du gain dans 20% des comptes**. Industrialiser via Terraform / Ansible une fois le runbook validé.

---

### 04 — EC2 — *justifier la recommandation*

![EC2 Rightsizing Reasons](screenshots/04-ec2-rightsizing-detail.png)

**Lecture FinOps**

- `Under-provisioning Reasons` vs `Over-provisioning Reasons` : Compute Optimizer **explicite la dimension limitante** (CPU, mémoire, réseau, disque, EBS) plutôt que de livrer un verdict opaque
- `Recommended Instance Family Changes` propose la **famille cible** (ex: `m5 → m6i`, `c5 → c6g` Graviton) — nouvelle génération + perf équivalente + ~10–20% moins cher
- `Potential Savings Histogram` visualise la **distribution des gains** : majorité de petits gains, queue longue de gros gains

> ℹ️ *Les métriques d'utilisation détaillées (CPU%, Memory%, IOPS) sont masquées sur cette démo publique anonymisée. Sur un compte AWS réel, elles affichent les courbes d'usage qui justifient chaque recommandation.*

**Action**
> La justification technique rend la reco **acceptable par l'équipe SRE**. Sans elle, le FinOps reste théorique. Toujours documenter le *why* avant le *what*.

---

### 05 — EBS — *au-delà du compute, le stockage*

![EBS Volumes Optimization](screenshots/05-ebs-volumes-optimization.png)

**Lecture FinOps**

- **10 278 volumes EBS** analysés, **$158K / mois** d'économies potentielles
- ~46% des volumes flaggés `NotOptimized`
- Tendance `Findings by Date` à la hausse → le gisement grossit avec le parc → besoin d'un **process FinOps continu**, pas d'un one-shot

**Le piège visible — `io1` vs `gp2`**

| Type actuel | Économies potentielles | Recommandation |
|---|---|---|
| **`io1`** | **$90.7K** 🥇 | Volumes haute-perf sur-provisionnés → bascule vers `gp3` |
| `gp2` | $36.0K | Migration `gp2 → gp3` (perf identique, ~20% moins cher) |

**Action**
> Le quick win médiatisé est `gp2 → gp3`. Le **vrai jackpot caché** est `io1 → gp3` — souvent oublié, perçu comme "sensible". Un audit *IOPS réelles vs IOPS provisionnées* révèle que la majorité des `io1` sont sur-provisionnés par excès de prudence.

---

### 06 — KPI Dashboard — *industrialiser le FinOps*

![KPI Dashboard — S3 Metrics Summary](screenshots/06-kpi-dashboard.png)

**Lecture FinOps**

Cette capture zoome sur la **S3 Metrics Summary** du KPI Dashboard — un seul des indicateurs stratégiques, mais révélateur :

- **S3 Storage Usage** : 111K → 156K GB en 3 mois (+40%) → croissance non maîtrisée du parc
- **S3 Unit Cost** baisse de $0.0326 → $0.0159 → effet bénéfique du tiering automatique (Intelligent Tiering à 59–68% de coverage)
- **S3 Standard Coverage** monte de 26% → 35% → **signal d'alerte** : on stocke de plus en plus en Standard alors que la cible mature est < 40%
- **S3 SIA / Glacier Instant Retrieval / Glacier Deep Archive** à 0% → **levier d'archivage non exploité**

**Lecture stratégique**

Au-delà du tactique (rightsizing), les indicateurs stratégiques que toute orga FinOps mature suit en hebdo :

| KPI | Cible typique |
|---|---|
| **Commitment coverage** (RI / Savings Plans) | > 80% |
| **Spot adoption rate** (workloads stateless) | > 30% |
| **Tagging compliance** | > 95% |
| **Storage class distribution** (S3 IA / Glacier) | < 40% en Standard |

**Action**
> Sans tagging > 95%, le showback / chargeback est impossible. Sans commitment coverage > 80%, l'orga laisse 30%+ d'économies "gratuites" sur la table. Ces deux métriques sont les **pré-requis non négociables** d'une démarche FinOps mature.

---

## 🎓 Lecture transversale

Les 6 captures suivent la boucle **FinOps Foundation** :

| Phase | Captures | Question |
|---|---|---|
| **Inform** | 01 — 02 | *Où va l'argent ? Où sont les opportunités ?* |
| **Optimize** | 03 — 04 — 05 | *Comment exécuter les recommandations ?* |
| **Operate** | 06 | *Comment industrialiser et mesurer la maturité ?* |

Chaque capture est traçable à une **action concrète** — pas une décoration de portfolio.

---

## 🔗 Ressources

- [CUDOS Framework officiel — AWS](https://catalog.workshops.aws/awscid/en-US)
- [FinOps Foundation — Framework](https://www.finops.org/framework/)
- Patterns SQL équivalents : [`../01-sql-finops-lab/queries/`](../01-sql-finops-lab/)
