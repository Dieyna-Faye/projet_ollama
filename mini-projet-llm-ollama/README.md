# Assistant conversationnel local (Python, Ollama, Streamlit)

Assistant qui exécute un LLM en local, sans API payante.

## Fonctionnalités
Conversation avec historique, réponses en streaming, choix du modèle, prompt système,
réglage de la température, nouvelle conversation, export TXT, gestion des erreurs.

## Installation
1. Installer Ollama : https://ollama.com/download
2. Télécharger et tester le modèle :

       ollama pull llama3.2:3b
       ollama run llama3.2:3b

3. Installer les dépendances :

       python -m venv .venv
       source .venv/bin/activate      # Windows : .venv\Scripts\activate
       pip install -r requirements.txt

4. Lancer : `streamlit run app.py`

## Modèle utilisé
Llama 3.2 3B (Meta) : modèle de texte d'environ 3 milliards de paramètres, à poids ouverts,
téléchargement d'environ 2 Go. Léger, il convient à un ordinateur portable, mais peut
se tromper sur des faits précis. Détails : `ollama show llama3.2:3b`.

## Structure
- `app.py` : interface Streamlit
- `llm.py` : appels à l'API HTTP d'Ollama
- `config.py` : paramètres
- `utils/history.py` : historique et export

## Capture d'écran
![Interface](screenshots/interface.png)
