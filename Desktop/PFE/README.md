# 🤖 Enterprise RAG System

> **Un système de Retrieval-Augmented Generation (RAG) intelligent et performant pour l'exploitation documentaire avec IA Grok**

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11+-green.svg)](https://www.python.org/)
[![Node.js](https://img.shields.io/badge/Node.js-18+-blue.svg)](https://nodejs.org/)
[![Next.js](https://img.shields.io/badge/Next.js-16-black.svg)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)

## 🚀 Vue d'ensemble

**Enterprise RAG System** est une solution complète et production-ready pour construire des assistants IA capables de comprendre et répondre à des questions sur vos documents. Grâce à la combinaison de la recherche sémantique, du re-ranking intelligent et du modèle Grok AI, le système fournit des réponses précises et contextualisées avec citations de sources.

### Cas d'usage
- 💼 Assistance documentaire en entreprise
- 📚 Analyse de documents techniques
- 🏢 Support client intelligent
- 📖 Portail de connaissances
- 🔍 Recherche sémantique avancée

---

## 📸 Aperçu du Projet

### Interface Principale
![Interface principale](./screenshots/screenshot_1_interface.png)

### Upload de Documents
![Upload réussi](./screenshots/screenshot_2_upload.png)

---

## ✨ Fonctionnalités Clés

| Fonctionnalité | Description |
|---|---|
| 🔍 **Recherche Sémantique** | Embeddings vectoriels avec `all-MiniLM-L6-v2` + similarity cosinus |
| 🤖 **Grok AI** | Intégration API xAI pour réponses contextualisées |
| 📄 **PDF Processing** | Extraction, nettoyage et chunking intelligent |
| 🛡️ **Anti-Hallucination** | Seuil de confiance + filtrage documentaire |
| 💬 **Dialogue Intelligent** | Détection de salutations + support multilingue |
| 🗄️ **Dual Storage** | Qdrant (production) + SQLite (développement) |
| 📊 **Re-ranking** | Cross-Encoder pour relevance optimization |

### Recherche Sémantique Avancée
- Embeddings vectoriels 384D avec `all-MiniLM-L6-v2`
- Recherche par similarité cosinus
- Re-ranking intelligent avec Cross-Encoder
- Top-K retrieval configurable (défaut: 10)

### Génération de Réponses
- Intégration API Grok (xAI)
- Réponses contextualisées basées sur vos documents
- Citations automatiques des sources (fichier + numéro de page)
- Métriques de confiance pour chaque réponse

### Traitement de Documents
- Extraction de texte avec pdfplumber
- Nettoyage automatique (en-têtes, pieds de page, URLs)
- Découpage intelligent : 1000 tokens, 200 overlap
- Métadonnées préservées (source, page, index)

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

## 📦 Installation & Démarrage Rapide

### ✅ Prérequis
```
✓ Python 3.11+
✓ Node.js 18+
✓ Clé API Grok (xAI) - https://x.ai
✓ Docker (optionnel pour production)
```

### 1️⃣ Clone & Configuration
```bash
git clone https://github.com/ELMANDOURIHAMZA/Enterprise-RAG-System.git
cd Enterprise-RAG-System

# Créer le fichier .env
echo "XAI_API_KEY=votre_clé_ici" > .env
```

### 2️⃣ Démarrage Local (Recommandé)
```bash
# Windows
start_no_docker.bat

# Linux/Mac
bash start_no_docker.sh
```

Le script installe automatiquement tout et lance :
- ✅ Backend FastAPI : `http://localhost:8000`
- ✅ Frontend Next.js : `http://localhost:3000`

### 3️⃣ Démarrage avec Docker
```bash
docker-compose up -d --build
```

---

---

## � Guide d'Utilisation

### Accéder à l'Application
1. Ouvrez `http://localhost:3000` dans votre navigateur
2. L'interface chat s'affiche avec un assistant prêt à répondre

### Uploader des Documents
1. Cliquez sur **"Upload PDF"** (haut droit)
2. Sélectionnez vos fichiers PDF
3. Attendez la notification de succès

### Poser des Questions
```
Exemples de questions intelligentes :
- "Quel est le sujet principal du document ?"
- "Résume les points clés de la section 3"
- "Quelles sont les recommandations mentionnées ?"
- "Quels sont les risques identifiés ?"
```

### Consulter les Sources
- Chaque réponse affiche les sources utilisées
- Cliquez sur les badges pour voir fichier + numéro de page
- Vérifiez la confiance (score) de la réponse

---

## �🔌 API REST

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
Enterprise-RAG-System/
├── backend/                         # 🔙 Code backend FastAPI
│   ├── main.py                      # Point d'entrée API
│   ├── ingestion_service.py        # Traitement PDF intelligent
│   ├── rag_service.py               # Pipeline RAG complet
│   └── vector_store_service.py     # Gestion Qdrant/SQLite
│
├── frontend-web/                    # 🎨 Application Next.js
│   ├── src/
│   │   ├── app/                     # Pages et layouts
│   │   ├── components/              # Composants React réutilisables
│   │   └── lib/                     # Utilitaires et helpers
│   └── package.json
│
├── config/                          # ⚙️ Configuration
│   └── settings.py                  # Variables d'environnement
│
├── data/                            # 📚 Données
│   ├── documents/                   # PDFs uploadés
│   └── evaluation/                  # Données de test
│
├── screenshots/                     # 📸 Captures d'écran
│
├── .env.example                     # Template de configuration
├── docker-compose.yml               # Orchestration Docker
├── requirements.txt                 # Dépendances Python
├── start_no_docker.bat              # Script démarrage Windows
├── start_no_docker.sh               # Script démarrage Unix
├── README.md                        # Ce fichier
├── FONCTIONNALITES.md               # Documentation complète
└── LICENSE                          # Licence MIT
```

---

## 🛠️ Stack Technique

### 🔙 Backend
| Technologie | Usage |
|---|---|
| **FastAPI** | Framework API moderne et performant |
| **Python 3.11+** | Langage principal |
| **Sentence Transformers** | Génération d'embeddings sémantiques |
| **pdfplumber** | Extraction de texte PDF |
| **Qdrant** | Base vectorielle haute performance |
| **SQLite** | Fallback local sans Docker |
| **Grok AI (xAI)** | Génération de réponses |

### 🎨 Frontend
| Technologie | Usage |
|---|---|
| **Next.js 16** | Framework React optimisé |
| **React 19** | Composants UI interactifs |
| **TypeScript** | Typage statique et sécurité |
| **TailwindCSS 4** | Styling utilitaire moderne |
| **Zustand** | Gestion d'état légère |
| **Framer Motion** | Animations fluides |
| **Lucide React** | Icônes SVG |

---

## 🔒 Sécurité & Confidentialité

- ✅ **On-Premise** : Toutes les données restent dans votre infrastructure
- ✅ **Pas de logs persistants** : Requêtes non stockées
- ✅ **Clé API sécurisée** : Stockée dans `.env` (ignored par Git)
- ✅ **.gitignore configuré** : `.env`, `.venv`, dépendances exclues
- ✅ **HTTPS ready** : Déploiement en production sécurisé

---

## 📊 Performance & Benchmarks

### Métriques Typiques
```
Recherche Vectorielle (10 docs)  : ~200ms
Re-ranking (10 docs)             : ~300ms
Génération Grok AI               : ~2-3s
Latence E2E (Requête → Réponse) : < 3.5s
```

### Optimisations
- ✅ Cache d'embeddings pour requêtes répétées
- ✅ Compression de documents avec overlap
- ✅ Filtrage par seuil de confiance
- ✅ Re-ranking intelligent pour pertinence

---

## 🆘 Dépannage Rapide

### ❌ Backend ne démarre pas
```bash
# Vérifier Python
py --version  # Doit être 3.11+

# Réinstaller dépendances
py -m pip install --upgrade -r requirements.txt
```

### ❌ Frontend ne démarre pas
```bash
# Vérifier Node.js
node --version  # Doit être 18+

# Réinstaller dépendances
cd frontend-web && npm install
```

### ❌ Erreur de clé API
```
Vérifier .env :
XAI_API_KEY=xai-votre_clé_ici

Obtenir une clé : https://x.ai
```

### ❌ Qdrant non disponible
Le système bascule automatiquement sur SQLite. Aucune action requise.

---

## 📚 Ressources & Liens

| Ressource | Lien |
|---|---|
| 🌐 **Grok AI API** | https://x.ai |
| 📖 **FastAPI Docs** | https://fastapi.tiangolo.com |
| ⚛️ **Next.js Docs** | https://nextjs.org/docs |
| 🔍 **Qdrant** | https://qdrant.tech |
| 🤗 **Sentence Transformers** | https://www.sbert.net |
| 🐳 **Docker** | https://docker.com |

---

## 📧 Support & Contact

- 👤 **Auteur** : Hamza El Mandouri
- 🐙 **GitHub** : [@ELMANDOURIHAMZA](https://github.com/ELMANDOURIHAMZA)
- 💼 **Projet** : Projet de Fin d'Études (Master 2)
- 📞 **Questions** : Ouvrir une [Issue](https://github.com/ELMANDOURIHAMZA/Enterprise-RAG-System/issues)

---

## 🎯 Roadmap

| Fonctionnalité | Statut | Priorité |
|---|---|---|
| Mémoire conversationnelle (Redis) | 🔄 Planifié | Haute |
| Recherche hybride (BM25 + vectorielle) | 🔄 Planifié | Haute |
| Support OCR (documents scannés) | 📋 Prévu | Moyenne |
| Support multi-format (DOCX, TXT, HTML) | 📋 Prévu | Moyenne |
| Authentification utilisateur | 📋 Prévu | Basse |
| Dashboards analytiques | 📋 Prévu | Basse |

---

## 📄 Licence

MIT License - Voir [LICENSE](LICENSE) pour plus de détails.

Libre d'utilisation pour l'éducation, la recherche et le commerce.

---

## ⭐ Contribuer

Les contributions sont les bienvenues ! Pour contribuer :

1. Forkez le projet
2. Créez une branche (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add AmazingFeature'`)
4. Pushez votre branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

---

<div align="center">

**Développé avec ❤️ pour l'exploitation intelligente de documents**

*Enterprise RAG System © 2025 - Tous droits réservés*

</div>
