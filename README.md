#  Ghost Agent: Autonomous Intelligence Scout

> Un agent de recherche autonome conçu pour transformer les données web non structurées en rapports d'intelligence stratégique exploitables.

##  Vue d'ensemble

**Ghost Agent** est un agent IA de type **ReAct (Reasoning + Acting)**. Contrairement aux outils de recherche classiques, il ne se contente pas de répondre à des questions à partir de ses connaissances internes. Il utilise des outils de navigation pour extraire des données en temps réel sur le web, éliminant ainsi les limites liées à la date de coupure (cut-off) des modèles d'IA traditionnels.



##  Fonctionnalités Clés

- **Web Scouting Autonome** : Utilise `BeautifulSoup` et `Requests` pour naviguer et extraire des informations fraîches.
- **Synthèse Cognitive Avancée** : Propulsé par le moteur **Gemini**, il analyse les données brutes pour identifier les tendances et les signaux faibles.
- **Intelligence en Temps Réel** : Accède aux dernières actualités et développements techniques indisponibles dans les bases de données d'entraînement statiques.
- **Briefing Stratégique** : Génère des rapports structurés incluant des analyses de développements, des prédictions et une évaluation des risques (Threat Level).

##  Installation

### Prérequis
- Python 3.10 ou supérieur
- Accès à l'interface CLI Gemini configuré

### Installation des dépendances
```bash
pip install -r requirements.txt

###  Utilisation
Pour lancer une session de recherche, exécutez le script principal :

Bash
python ghost.py
