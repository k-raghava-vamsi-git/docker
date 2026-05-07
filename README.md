# Docker Projects Portfolio

This repository contains a collection of Docker projects demonstrating various containerization concepts, from basic Python applications to full-stack web applications with database integration.

## Project Overview

### 1. my_first_app
**Description:** A foundational Docker project showcasing a simple Python application containerization.

**Purpose:** Learning basic Docker concepts - how to containerize a simple Python script.

**Contents:**
- `main.py` - A function-based script that prints "printing {i} time" 100 times
- `main_app.py` - Script logic for the same functionality
- `Dockerfile` - Base Python 3.11.15-slim image, sets working directory to /my_first_app
- `pyproject.toml` - Project configuration with Python >=3.10 requirement

**Technology Stack:**
- Python 3.11.15-slim
- No external dependencies

**How It Works:**
The Dockerfile copies the entire project directory into the container and executes `main_app.py`, which runs a simple loop printing messages 100 times. This serves as an introductory example of packaging a Python script in a Docker container.

---

### 2. my_first_web_app
**Description:** A basic Flask web application containerized with Docker.

**Purpose:** Demonstrates containerizing a web application with Flask framework.

**Contents:**
- `main.py` - Flask application that serves a simple HTTP endpoint
- `Dockerfile` - Python 3.11-slim image with dependency installation from pyproject.toml
- `pyproject.toml` - Project config with Flask dependency

**Technology Stack:**
- Python 3.11-slim
- Flask (web framework)

**How It Works:**
The application creates a Flask web server running on 0.0.0.0:5000 with a single endpoint "/" that returns "Hello Chetta manishi...". The Dockerfile uses a multi-step approach: first copying only pyproject.toml to cache dependencies, then copying the remaining code. This optimization improves Docker build performance.

**Endpoint:**
- GET `/` - Returns greeting message

---

### 3. docker_compose
**Description:** A multi-container application using Docker Compose with PostgreSQL database backend.

**Purpose:** Demonstrates Docker Compose orchestration with multiple interconnected services.

**Structure:**
- `database/` - PostgreSQL database service
  - `Dockerfile` - Builds a Python image for database utilities (if needed)
  - `init.sql` - SQL initialization script creating the 'city' table
  - `main.py` - Database utility script
  - `pyproject.toml` - Database service dependencies

- `web_app/` - Flask web application service
  - `app.py` - Flask application with PostgreSQL integration
  - `Dockerfile` - Python 3.11-slim with Flask, cryptography, psycopg2-binary
  - `pyproject.toml` - Web app dependencies

**Technology Stack:**
- PostgreSQL 14.22 (database service)
- Python 3.11-slim (application runtime)
- Flask (web framework)
- psycopg2-binary (PostgreSQL adapter)
- cryptography library

**Docker Compose Configuration:**
- `my_pgs_db` service: PostgreSQL container on port 5444 (mapped to 5432 internally)
  - Environment: PostgreSQL user, password, and database configuration
  - Volumes: Persistent data storage and SQL initialization script
  - Health checks enabled
  - Shared memory configuration (128mb)

- `my_web_app` service: Flask application
  - Built from `web_app/` directory
  - Depends on PostgreSQL service
  - Connected to the same network as database

**Database Schema:**
```sql
CREATE TABLE IF NOT EXISTS city (
    city VARCHAR(255) NOT NULL,
    country VARCHAR(255) NOT NULL,
    population INT NOT NULL
);
```

**Application Features:**
The Flask application connects to PostgreSQL and provides:
- GET `/` - Displays a form to insert city data and lists all saved records
- POST `/submit` - Handles form submission to insert city, country, and population into the database
- Displays saved records in an HTML table with styling

**How It Works:**
The docker-compose.yml orchestrates both services. PostgreSQL initializes with the city table, and the Flask app connects to it using psycopg2. Users can submit city data through a web form, which persists in the PostgreSQL database. The application queries and displays all saved records.

---

### 4. web_mysql_app
**Description:** A full-stack web application using Docker Compose with MySQL database backend.

**Purpose:** Demonstrates multi-container Docker Compose setup with MySQL instead of PostgreSQL.

**Structure:**
- `database/` - MySQL database service
  - `Dockerfile` - Python image for database utilities
  - `init.sql` - SQL initialization script for database and table creation
  - `main.py` - Database utility script
  - `pyproject.toml` - Database service dependencies

- `web_app/` - Flask web application service
  - `app.py` - Flask application with MySQL integration
  - `Dockerfile` - Python 3.11-slim with Flask, cryptography, pymysql
  - `pyproject.toml` - Web app dependencies (Flask, pymysql)

**Technology Stack:**
- Python 3.11-slim (application runtime)
- Flask (web framework)
- MySQL (database service)
- pymysql (MySQL adapter for Python)
- cryptography library

**Database Schema:**
```sql
CREATE DATABASE IF NOT EXISTS my_db;

USE my_db;

CREATE TABLE IF NOT EXISTS city (
    city VARCHAR(255) NOT NULL,
    country VARCHAR(255) NOT NULL,
    population INT NOT NULL
);
```

**Application Features:**
Similar to the docker_compose project, but uses MySQL:
- GET `/` - Displays a form to insert city data and lists saved records
- POST `/submit` - Handles form submission to persist city data
- Provides a user-friendly HTML interface with form validation and styled table display

**How It Works:**
The MySQL database initializes with the city table during container startup. The Flask application connects via pymysql, allowing users to submit and view city data. This project is nearly identical to the docker_compose project but uses MySQL as the database backend instead of PostgreSQL, demonstrating the flexibility of containerized applications.

---

## Key Differences Between Projects

| Project | Type | Database | Framework | Complexity |
|---------|------|----------|-----------|-----------|
| my_first_app | CLI Script | None | None | Beginner |
| my_first_web_app | Web App | None | Flask | Intermediate |
| docker_compose | Web App + DB | PostgreSQL | Flask | Advanced |
| web_mysql_app | Web App + DB | MySQL | Flask | Advanced |

---

## Common Features Across Projects

1. **Dockerization:** All projects use Dockerfile for containerization
2. **Python-based:** All use Python as the primary language
3. **Base Image:** Most use python:3.11-slim for lightweight containers
4. **Configuration:** Projects use pyproject.toml for dependency management

---

## Usage Summary

- **my_first_app:** Simple containerized script for learning Docker basics
- **my_first_web_app:** First step toward web application containerization
- **docker_compose:** Production-ready pattern with PostgreSQL database
- **web_mysql_app:** Production-ready pattern with MySQL database

All multi-container projects demonstrate the power of Docker Compose for managing complex applications with multiple interdependent services.