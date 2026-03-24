# Claude-like Document Engine (Local)

Motor local para generar documentos estructurados usando Ollama.

## Features
- Detección automática de documentos
- Salida en Markdown limpio
- Exportación a DOCX y PDF
- Funciona 100% local

## Stack
- Ollama
- FastAPI
- React

## Quick Start

### 1. Levantar servicios
docker-compose up --build

### 2. Descargar modelo
docker exec -it ollama ollama pull llama3

### 3. Frontend
cd frontend
npm install
npm start

## Uso

Ejemplos:
- crear contrato de servicios
- plan de negocio fintech
- manual operativo

## Roadmap
- Editor tipo Notion
- Exportación directa desde UI
- Memoria con Redis
