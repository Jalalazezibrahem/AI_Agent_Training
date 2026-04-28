#  AI Systems Collection

This repository contains a set of practical AI projects focused on building real-world AI-powered applications using modern tools like FastAPI, OpenAI/OpenRouter, and vector search.

The goal of these projects is to move beyond simple chatbots and explore how AI can be integrated into actual products.

---

##  Projects Included

### 1. AI Customer Support Agent

An intelligent chatbot that answers user questions based on:

- Company documents (RAG)
- Conversation history
- External APIs (e.g. weather)

#### Features:
- Context-aware responses using uploaded files
- Chat memory per user
- Tool usage (function calling)
- Simple web interface
- File upload + document understanding

---

### 2. Configurable AI Business System

A flexible AI system that adapts its behavior based on the company profile.

Instead of building a custom chatbot for each business, this system allows dynamic configuration.

#### What it does:
- Analyze customer messages
- Detect intent & sentiment
- Score leads (cold / warm / hot)
- Suggest business actions
- Generate smart replies

#### Example use cases:
- Online course platforms
- E-commerce stores
- Real estate companies

#### Tech highlights:
- FastAPI backend
- PostgreSQL database
- SQLAlchemy ORM
- AI-driven decision logic

---

### 3. Autonomous Research Agent

A simple research agent that can:

- Take a topic as input
- Break it into sub-questions
- Search and gather information
- Generate structured answers

This project focuses on agent-like behavior and multi-step reasoning.

---

##  Tech Stack

- Python
- FastAPI / Flask
- OpenAI / OpenRouter APIs
- PostgreSQL / SQLite
- FAISS (vector search)
- Sentence Transformers
- HTML + Jinja

---

## Purpose

These projects are built as hands-on learning experiments to explore:

- AI application development
- Backend integration with AI
- Retrieval-Augmented Generation (RAG)
- Building configurable AI systems
- Moving from demos → real products

