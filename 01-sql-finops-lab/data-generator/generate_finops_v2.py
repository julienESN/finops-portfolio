"""
generate_finops_v2.py
---------------------
Génère deux datasets synthétiques avec événements FinOps injectés :
  - synthetic_cur_v2.csv      (format AWS CUR simplifié)
  - synthetic_billing_v2.csv  (format GCP Billing Export simplifié)

Événements injectés :
  - Drift RDS +9.7% (croissance silencieuse semaine après semaine)
  - Spike CloudWatch ×8 (anomalie ponctuelle sur 1 jour)
  - Zombie EC2 (instance qui tourne sans usage business)

Usage:
    python generate_finops_v2.py
"""

# TODO: implémenter la génération
# - 90 jours d'historique
# - granularité journalière
# - injection contrôlée des 3 événements
# - export CSV dans ../data/
