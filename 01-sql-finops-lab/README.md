# 01 — SQL FinOps Lab

Lab cross-cloud **AWS Athena + GCP BigQuery** sur données synthétiques
réalistes, avec événements business injectés pour reproduire les patterns
FinOps les plus courants.

## 🎯 Objectif

Démontrer la maîtrise des **window functions SQL** appliquées à l'analyse
de coûts cloud : détection de drift, spike, zombie, et calcul des
indicateurs WoW / MoM / running total / moyenne mobile.

## 📊 Données

Deux datasets synthétiques générés par `data-generator/generate_finops_v2.py` :

| Fichier | Source | Format | Événements injectés |
|---|---|---|---|
| `data/synthetic_cur_v2.csv` | AWS CUR | CSV | Drift RDS +9.7%, spike CloudWatch ×8 |
| `data/synthetic_billing_v2.csv` | GCP Billing Export | CSV | Zombie EC2-like, drift réseau |

## 🔍 Requêtes

Chaque requête est implémentée **en parallèle Athena (Presto)** et
**BigQuery (StandardSQL)** pour comparer les dialectes.

| ID | Pattern | Window function | Cas d'usage FinOps |
|---|---|---|---|
| Q5 | Week-over-Week | `LAG()` | Détecter dérives hebdomadaires |
| Q6 | Running total | `SUM() OVER` | Suivi cumulé du budget mensuel |
| Q7 | Moving Average 7j | `AVG() OVER` | Lisser le bruit pour repérer tendance |
| Q8 | Month-over-Month | `LAG() + %` | Variation mensuelle par service |

## 🗂️ Structure

```
01-sql-finops-lab/
├── data-generator/
│   └── generate_finops_v2.py
├── data/
│   ├── synthetic_cur_v2.csv
│   └── synthetic_billing_v2.csv
└── queries/
    ├── athena/    (Presto SQL)
    └── bigquery/  (Standard SQL)
```

## ▶️ Reproduire le lab

```bash
# 1. Régénérer les données synthétiques
python data-generator/generate_finops_v2.py

# 2. Charger dans Athena ou BigQuery
# 3. Exécuter les requêtes du dossier queries/
```
