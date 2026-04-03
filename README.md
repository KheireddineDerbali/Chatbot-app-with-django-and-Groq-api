# 🤖 Plateforme d'IA Hybride - Chatbot & Vision

Une application web Django combinant un chatbot alimenté par l'API Groq et une analyse d'images locale utilisant TensorFlow.js.

## ✨ Fonctionnalités

- **Chatbot Informatique** : Assistant IA spécialisé dans les questions informatiques utilisant le modèle Llama 3.3 via Groq
- **Vision par Ordinateur** : Analyse d'images locale avec MobileNet (TensorFlow.js) - aucune donnée envoyée sur internet
- **Interface Responsive** : Design moderne avec Bootstrap 5
- **Architecture Hybride** : Combinaison de traitement cloud (chatbot) et local (vision)

## 🛠️ Technologies Utilisées

- **Backend** : Django 6.0.3
- **IA Chatbot** : Groq API (Llama 3.3-70B)
- **Vision IA** : TensorFlow.js + MobileNet
- **Frontend** : HTML5, CSS3, JavaScript
- **UI Framework** : Bootstrap 5.3.0
- **Base de données** : SQLite3

## 📋 Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- Git
- Un navigateur web moderne

## 🚀 Installation

### 1. Cloner le repository

```bash
git clone https://github.com/votre-username/plateforme-ia-hybride.git
cd plateforme-ia-hybride
```

### 2. Créer un environnement virtuel

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configuration de l'API Groq

1. Créer un compte sur [Groq](https://groq.com)
2. Obtenir une clé API
3. Copier le fichier d'exemple d'environnement :
   ```bash
   cp .env.example .env
   ```
4. Modifier le fichier `.env` avec votre clé API :
   ```
   GROQ_API_KEY=votre-vraie-cle-api-groq
   ```

### 5. Appliquer les migrations Django

```bash
python manage.py migrate
```

### 6. Lancer le serveur de développement

```bash
python manage.py runserver 8000
```

L'application sera accessible sur `http://127.0.0.1:8000/`

## 📖 Utilisation

### Interface Web

1. **Chatbot** : Posez vos questions informatiques dans le champ de gauche
2. **Vision** : Téléchargez une image pour l'analyser localement avec l'IA

### API Endpoints

- `GET /` : Page principale
- `POST /chat-api/` : Endpoint du chatbot
  - Paramètre : `message` (string)
  - Retour : `{"reply": "réponse de l'IA"}`

## 🏗️ Structure du Projet

```
plateforme-ia-hybride/
├── ai_app/                    # Application Django principale
│   ├── migrations/           # Migrations de base de données
│   ├── templates/ai_app/     # Templates HTML
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── services.py           # Service Groq API
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── outils_IA/                # Configuration Django
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3                # Base de données
├── manage.py                 # Script de gestion Django
├── requirements.txt          # Dépendances Python
└── README.md
```

## 🔧 Configuration

### Variables d'environnement

Pour la production, créez un fichier `.env` (non commité dans Git) :

```
GROQ_API_KEY=votre-cle-api-groq
DEBUG=False
SECRET_KEY=votre-cle-secrete-django
```

⚠️ **Important** : Le fichier `.env` est dans `.gitignore` et ne doit jamais être commité.

### Paramètres Django

Les paramètres principaux sont dans `outils_IA/settings.py` :
- `DEBUG` : Mode développement
- `ALLOWED_HOSTS` : Hôtes autorisés
- `LANGUAGE_CODE` : 'fr-fr' pour le français

## 🤝 Contribution

1. Fork le projet
2. Créer une branche pour votre fonctionnalité (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📝 Licence

Ce projet est sous licence MIT - voir le fichier [LICENSE](LICENSE) pour plus de détails.

## ⚠️ Avertissements

- **Clé API** : Ne jamais commiter votre clé Groq API dans le code
- **Production** : Cette configuration est pour le développement uniquement
- **Données** : L'analyse d'images se fait localement, aucune donnée n'est envoyée sur internet

## 🐛 Dépannage

### Erreur CSRF
Si vous avez des erreurs CSRF, vérifiez que `@csrf_exempt` est bien appliqué sur la vue API.

### Erreur API Groq
Vérifiez que votre clé API est valide et que vous avez du crédit sur Groq.

### Problèmes de dépendances
Recréez l'environnement virtuel et réinstallez les dépendances :
```bash
deactivate
rm -rf venv
python -m venv venv
source venv/bin/activate  # ou venv\Scripts\activate sur Windows
pip install -r requirements.txt
```

## 📞 Support

Pour des questions ou des problèmes, ouvrez une issue sur GitHub.

---

**Note** : Ce projet a été créé à des fins éducatives et expérimentales. Aucun outil d'IA n'a été utilisé dans le développement du code lui-même.