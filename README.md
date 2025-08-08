# Chatbot Municipal – Demo (RAG + Groq + FastAPI + React)

Aplicación full-stack para responder consultas ciudadanas de un municipio utilizando **React** en el frontend y **FastAPI** en el backend con un sistema **RAG** (Retrieval Augmented Generation) sobre documentos oficiales.

---

## Estructura del proyecto

```
┌── backend/
│ ├── data/
│ │ ├── documents/ # Corpus oficial municipal (.txt)
│ │ │ ├── carnet.txt
│ │ │ ├── dni.txt
│ │ │ ├── documento.txt
│ │ │ ├── habilitacion.txt
│ │ │ ├── impuesto.txt
│ │ │ ├── licencia_conducir.txt
│ │ │ ├── municipio.txt
│ │ │ ├── pago.txt
│ │ │ ├── permiso.txt
│ │ │ └── tramite.txt
│ │ ├── faiss_index/ # Índice FAISS generado
│ │ ├── filenames.txt
│ │ └── index.faiss
│ ├── domain_verifier.py # Filtro de dominio temático
│ ├── generate_index.py # Construcción del índice FAISS
│ ├── main.py # API FastAPI (endpoint /ask)
│ ├── openai_client.py # Cliente Groq (Llama 3)
│ ├── rag.py # Recuperación de contexto
│ ├── requirements.txt # Dependencias Python
│ └── test_api.py # Pruebas API
├── frontend/chatbot-ui/
├── src/ # Componentes React
│ ├── App.jsx
│ ├── ChatBox.jsx
│ ├── main.jsx
│ └── estilos
├── public/
├── package.json
└── vite.config.js
```

---

## Diagrama de la arquitectura
```
┌──────────────────────────┐
│        Usuario           │
│  (Navegador / Chat UI)   │
└────────────┬─────────────┘
             │  Pregunta
             ▼
┌──────────────────────────┐
│  Frontend (React + Vite) │
│  Componente ChatBox.jsx  │
└────────────┬─────────────┘
             │ HTTP POST /ask
             ▼
┌──────────────────────────┐
│   Backend (FastAPI)      │
│       main.py            │
└───────┬───────┬──────────┘
        │       │
        │       ▼
        │  ┌──────────────────────────┐
        │  │ domain_verifier.py       │
        │  │ Filtra si es tema válido │
        │  └──────────────────────────┘
        │
        ▼
┌──────────────────────────┐
│        rag.py            │
│ Busca contexto en FAISS  │
└──────────┬───────────────┘
           │
           ▼
┌──────────────────────────┐
│  Índice FAISS            │
│ (faiss_index/*.faiss)    │
└──────────┬───────────────┘
           │ Contexto relevante
           ▼
┌──────────────────────────┐
│ openai_client.py (Groq)  │
│ Modelo Llama 3           │
└──────────┬───────────────┘
           │ Respuesta en español
           ▼
┌──────────────────────────┐
│  Frontend (React)        │
│ Muestra respuesta en UI  │
└──────────────────────────┘
```

---

## Requisitos

- **Python 3.10+**
- **Node.js 18+**
- **Groq API Key** en `backend/.env`:
  `GROQ_API_KEY=tu_api_key`

---

## Datos y búsqueda semántica

El bot utiliza como base de conocimiento los archivos `.txt` en `backend/data/documents/`.  
Para buscar respuestas relevantes:

1. Los textos se convierten en embeddings con `all-MiniLM-L6-v2`.
2. Se almacenan en un índice FAISS (`faiss_index/`).
3. El backend recupera el documento más relevante y lo pasa al modelo de Groq.

---

## Instalación

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Backend
```
cd frontend/chatbot-ui
npm install
```

---

## Construcción o actualización del índice
Cada vez que cambies o agregues archivos `.txt` en `documents`:
```
cd backend
python generate_index.py
```
Esto actualizará `filenames.txt` e `index.faiss` en `faiss_index/`.

---

## Ejecución
### Backend
```
cd backend
uvicorn main:app --reload
```
### Frontend
```
cd frontend/chatbot-ui
npm run dev
```
Por defecto:
* Backend → `http://localhost:8000`
* Frontend → `http://localhost:5173`

---

## Flujo de trabajo
1. Usuario envía consulta desde el chat en el frontend.
2. FastAPI recibe en `/ask` → valida con `domain_verifier.py`.
3. Si es válida, rag.py busca contexto en FAISS.
4. openai_client.py envía prompt a Groq (Llama 3).
5. Devuelve la respuesta al frontend.

---

## Probar API
```
cd backend
python test_api.py
```
o con cURL:
```
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"¿Cómo renuevo mi licencia de conducir?"}'
```

---

## Scripts útiles
### Backend
* `python generate_index.py` – reconstruye índice FAISS
* `uvicorn main:app --reload` – API en modo dev

### Frontend
* `npm run dev` – servidor de desarrollo
* `npm run build` – build de producción
* `npm run preview` – vista previa de build

---

## Contribución
1. `git checkout -b feature/mi-cambio`
2. `git commit -m "feat: agrega X"`
3. `git push origin feature/mi-cambio`
4. Abrir un Pull Request