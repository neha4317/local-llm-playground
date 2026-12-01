
# Local LLM Playground

A hands-on Python project for interacting with locally hosted Large Language Models (LLMs) using **Ollama** and **Llama 3.2**.

This project explores the fundamentals of Generative AI and LLM application development, starting with basic model interaction and gradually progressing towards conversational AI, prompt engineering, and advanced AI applications.

## Project Overview

Local LLM Playground provides a practical environment to experiment with locally running Large Language Models without depending on cloud-based AI APIs.

The objective is to understand how LLMs work, integrate them with Python applications, experiment with prompts, and build practical Generative AI solutions.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Application development |
| Ollama | Local LLM runtime |
| Llama 3.2 | Large Language Model |
| uv | Python package and project management |
| PyCharm | Development environment |
| Git & GitHub | Version control |

## Architecture

```text
Python Application
       |
       v
Ollama Python Library
       |
       v
Ollama Local Runtime
       |
       v
Llama 3.2 Model
       |
       v
AI Generated Response
```

## Prerequisites

Ensure the following are installed:

- Python 3.14
- uv
- Ollama
- Git
- PyCharm (or any Python IDE)

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd local-llm-playground
```

### 2. Install project dependencies

```bash
uv sync
uv add ollama
```

### 3. Download and run the Llama 3.2 model

```bash
ollama pull llama3.2
```

Verify the model:

```bash
ollama list
```

### 4. Verify Ollama connectivity

```bash
curl http://localhost:11434/api/tags
```

### 5. Run the application

```bash
uv run python main.py
```

## Current Implementation

- Python integration with Ollama.
- Local LLM interaction using Llama 3.2.
- Sending prompts and receiving AI-generated responses.

## Planned Enhancements

The project will progressively introduce the following capabilities:

1. Interactive LLM Chat Interface.
2. System Prompt Configuration.
3. Prompt Engineering Playground.
4. Conversation History Management.
5. Model Parameter Configuration.
6. Streaming LLM Responses.
7. Response Time and Token Usage Analysis.
8. Streamlit-based Web Interface.
9. Multi-model Support.
10. Advanced LLM Application Integration.

## Learning Objectives

- Understand Large Language Models and Generative AI.
- Learn Python-based LLM integration.
- Explore prompt engineering techniques.
- Understand model inference and generation parameters.
- Build conversational AI applications.
- Establish foundations for RAG and AI Agent development.

## Project Roadmap

This repository is developed incrementally as part of a hands-on AI Engineering learning journey.

The long-term objective is to extend this playground into practical AI applications involving:

- Retrieval-Augmented Generation (RAG).
- Semantic Search.
- AI Agents.
- Tool Calling.
- Model Context Protocol (MCP).
- Enterprise AI Solutions.

## License

This project is intended for learning, experimentation, and educational purposes.
