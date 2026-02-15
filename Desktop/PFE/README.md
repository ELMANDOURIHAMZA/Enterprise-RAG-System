# 🤖 Enterprise RAG System

**Système RAG (Retrieval-Augmented Generation) avec Grok AI**

Un système de question-réponse intelligent basé sur vos documents PDF, utilisant la recherche sémantique, le re-ranking et l'IA Grok pour des réponses précises avec citations de sources.

---

## 📸 Aperçu du Projet

### Interface Principale
![Interface principale](./screenshots/screenshot_1_interface.png)

*Interface de chat moderne avec message de bienvenue, bouton d'upload et indicateur de statut système*

### Upload de Documents
![Upload réussi](./screenshots/screenshot_2_upload.png)

*Notification de succès après l'upload d'un document PDF avec compteur de chunks créés*

---

## ✨ Fonctionnalités Principales

### 🔍 **Recherche Sémantique Avancée**
- Embeddings vectoriels avec `all-MiniLM-L6-v2` (384 dimensions)
- Recherche par similarité cosinus
- Re-ranking intelligent avec Cross-Encoder
- Top-K retrieval configurable (défaut: 10 documents)

### 🤖 **Génération de Réponses avec Grok AI**
- Intégration API Grok (xAI)
- Réponses contextualisées basées sur vos documents
- Citations automatiques des sources (fichier + numéro de page)
- Métriques de confiance pour chaque réponse

### 📄 **Traitement de Documents PDF**
- Extraction de texte avec pdfplumber
- Nettoyage automatique (en-têtes, pieds de page, URLs)
- Découpage intelligent (chunking) : 1000 tokens, 200 overlap
- Métadonnées préservées (source, page, index)

### 🛡️ **Anti-Hallucination**
- Seuil de confiance configurable (défaut: 0.7)
- Réponse honnête si contexte insuffisant
- Filtrage des documents peu pertinents

### 💬 **Détection de Salutations**
- Reconnaissance automatique des salutations
- Réponses conversationnelles sans recherche documentaire
- Support multilingue (français, anglais)

### 🗄️ **Stockage Vectoriel Dual-Mode**
- **Qdrant** (production) : Base vectorielle haute performance
- **SQLite** (développement) : Fallback automatique sans Docker
- Basculement transparent selon la disponibilité

---

## 🏗️ Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│  Frontend   │─────▶│   Backend    │─────▶│   Qdrant    │
│  (Next.js)  │      │  (FastAPI)   │      │ Vector Store│
└─────────────┘      └──────────────┘      └─────────────┘
                            │
                            ▼
                     ┌──────────────┐
                     │   Grok AI    │
                     │   (xAI API)  │
                     └──────────────┘
```

### Flux de Données RAG

```
Documents PDF
    ↓
Extraction (pdfplumber) → Nettoyage → Chunking
    ↓
Embeddings (SentenceTransformers) → Stockage Qdrant
    ↓
Question Utilisateur → Recherche Vectorielle (Top 10)
    ↓
Re-ranking (Cross-Encoder) → Filtrage par Confiance
    ↓
Construction du Contexte → Génération Grok AI → Réponse + Sources
```

---

## 📦 Installation

### Prérequis
- **Python 3.11+**
- **Node.js 18+**
- **Clé API Grok** (obtenir sur [x.ai](https://x.ai))
- **Docker** (optionnel, pour mode production)

### Installation Rapide

1. **Cloner le projet**
   ```bash
   cd c:\Users\Ahmed\Desktop\PFE
   ```

2. **Configurer la clé API**
   
   Éditez le fichier `.env` :
   ```env
   XAI_API_KEY=votre_clé_api_ici
   ```

3. **Démarrer le projet**
   ```bash
   start_no_docker.bat
   ```

   Le script va automatiquement :
   - ✅ Installer les dépendances Python
   - ✅ Installer les dépendances Node.js
   - ✅ Lancer le backend sur `http://localhost:8000`
   - ✅ Lancer le frontend sur `http://localhost:3000`

---

## 🚀 Utilisation

### 1️⃣ Accéder à l'Interface

Ouvrez votre navigateur : **http://localhost:3000**

### 2️⃣ Uploader des Documents

1. Cliquez sur le bouton **"Upload PDF"** en haut à droite
2. Sélectionnez un ou plusieurs fichiers PDF
3. Attendez la confirmation : "✅ Successfully uploaded X document(s)!"

### 3️⃣ Poser des Questions

Tapez votre question dans la barre de chat et appuyez sur **Entrée** ou cliquez sur l'icône d'envoi.

**Exemples de questions** :
- "Quel est le sujet principal du document ?"
- "Résume les points clés de la section 3"
- "Quelles sont les recommandations mentionnées ?"

### 4️⃣ Consulter les Sources

Chaque réponse de l'IA affiche les sources utilisées sous forme de badges cliquables :
- **Nom du fichier**
- **Numéro de page**

---

## 🔌 API REST

### Endpoints Disponibles

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/health` | GET | Vérification de l'état du système |
| `/chat` | POST | Poser une question (RAG complet) |
| `/ingest` | POST | Uploader et ingérer des PDFs |
| `/collections` | GET | Statistiques de la collection |
| `/collections` | DELETE | Supprimer tous les documents |
| `/docs` | GET | Documentation Swagger interactive |

### Exemple d'Utilisation

**Poser une question** :
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"query": "Quel est le sujet du document ?"}'
```

**Réponse** :
```json
{
  "answer": "Le document traite de...",
  "sources": [
    {"file": "document.pdf", "page": 3},
    {"file": "document.pdf", "page": 5}
  ],
  "confidence": 0.92
}
```

### Documentation Interactive

Accédez à la documentation Swagger : **http://localhost:8000/docs**

---

## ⚙️ Configuration

Toutes les configurations se trouvent dans le fichier `.env` :

```env
# API Grok
XAI_API_KEY=votre_clé_api

# Qdrant (Docker uniquement)
QDRANT_HOST=localhost
QDRANT_PORT=6333

# Backend
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000

# Paramètres RAG
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
RETRIEVAL_TOP_K=10
RERANKER_THRESHOLD=0.5
HALLUCINATION_THRESHOLD=0.7
```

---

## 🐳 Déploiement Docker (Production)

### Démarrer avec Docker Compose

```bash
docker-compose up -d --build
```

**Services lancés** :
- **Qdrant** : `http://localhost:6333`
- **Backend** : `http://localhost:8000`
- **Frontend** : `http://localhost:3000`

### Arrêter les Services

```bash
docker-compose down
```

### Voir les Logs

```bash
# Tous les services
docker-compose logs -f

# Service spécifique
docker-compose logs -f backend
```

---

## 📁 Structure du Projet

```
PFE/
├── backend/                    # Code backend FastAPI
│   ├── main.py                 # Point d'entrée API
│   ├── ingestion_service.py   # Traitement PDF
│   ├── rag_service.py          # Pipeline RAG + Grok
│   └── vector_store_service.py # Gestion Qdrant/SQLite
│
├── frontend-web/               # Application Next.js
│   ├── src/
│   │   ├── app/                # Pages Next.js
│   │   ├── components/         # Composants React
│   │   └── lib/                # Utilitaires
│   └── package.json
│
├── config/                     # Configuration
│   └── settings.py             # Variables d'environnement
│
├── data/                       # Données
│   └── documents/              # PDFs uploadés
│
├── .env                        # Configuration (clé API)
├── docker-compose.yml          # Orchestration Docker
├── requirements.txt            # Dépendances Python
├── start_no_docker.bat         # Script de démarrage local
├── README.md                   # Ce fichier
└── FONCTIONNALITES.md          # Documentation des fonctionnalités
```

---

## 🛠️ Technologies Utilisées

### Backend
- **FastAPI** : Framework web moderne et rapide
- **Sentence Transformers** : Embeddings sémantiques
- **pdfplumber** : Extraction de texte PDF
- **Qdrant** : Base de données vectorielle
- **SQLite** : Fallback pour développement local
- **Grok AI** : Génération de réponses (xAI)

### Frontend
- **Next.js 16** : Framework React
- **TypeScript** : Typage statique
- **TailwindCSS 4** : Styling moderne
- **Framer Motion** : Animations fluides
- **Zustand** : Gestion d'état
- **Lucide React** : Icônes

---

## 🔒 Sécurité & Confidentialité

- ✅ **Déploiement on-premise** : Toutes les données restent dans votre infrastructure
- ✅ **Pas de logs persistants** : Les requêtes ne sont pas stockées
- ✅ **Clé API sécurisée** : Stockée dans `.env` (non commitée)
- ✅ **Gitignore configuré** : Exclut `.env`, `.venv`, etc.

---

## 📊 Performance

### Benchmarks Typiques
- **Recherche vectorielle** : ~200ms (10 documents)
- **Re-ranking** : ~300ms (10 documents)
- **Génération Grok AI** : ~2-3 secondes
- **Latence totale (E2E)** : < 3.5 secondes

---

## 🆘 Dépannage

### ❌ Backend ne démarre pas

**Vérifiez Python** :
```bash
py --version  # Doit afficher 3.11+
```

**Réinstallez les dépendances** :
```bash
py -m pip install -r requirements.txt
```

### ❌ Frontend ne démarre pas

**Vérifiez Node.js** :
```bash
node --version  # Doit afficher 18+
```

**Réinstallez les dépendances** :
```bash
cd frontend-web
npm install --legacy-peer-deps
```

### ❌ Erreur "XAI_API_KEY not configured"

Vérifiez que votre clé API est bien définie dans `.env` :
```env
XAI_API_KEY=xai-votre_clé_ici
```

### ❌ Qdrant non disponible

Le système bascule automatiquement sur SQLite. Aucune action requise pour le développement local.

---

## 📚 Documentation Complémentaire

- **[FONCTIONNALITES.md](./FONCTIONNALITES.md)** : Liste détaillée de toutes les fonctionnalités
- **[API Documentation](http://localhost:8000/docs)** : Swagger UI interactif

---

## 👨‍🎓 Projet Académique

**Projet de Fin d'Études (PFE) - Master 2 / Ingénieur**

**Thème** : Système RAG Enterprise pour l'exploitation de connaissances documentaires

**Technologies** : FastAPI, Next.js, Qdrant, Grok AI, Sentence Transformers

**Période** : 6 mois

---

## 📝 Licence

Projet académique - Utilisation libre pour l'éducation et le commerce.

---

## 🎯 Prochaines Améliorations

- [ ] Mémoire conversationnelle (Redis)
- [ ] Recherche hybride (BM25 + vectorielle)
- [ ] Support OCR (documents scannés)
- [ ] Support multi-format (DOCX, TXT, HTML)
- [ ] Authentification utilisateur
- [ ] Dashboards analytiques

---

**Développé avec ❤️ pour l'exploitation intelligente de documents**
