# Docker Commands Guide for Beginners

This guide provides step-by-step commands to build, run, and understand each project in this Docker portfolio.

## Prerequisites

Before running any commands, ensure you have Docker and Docker Compose installed:

```bash
# Check Docker version
docker --version

# Check Docker Compose version
docker compose --version
```

---

## Common Docker Commands Reference

### Build Commands
```bash
# Build an image from Dockerfile
docker build -t image_name:tag .

# Build with specific Dockerfile
docker build -f Dockerfile -t image_name:tag .

# View all images
docker images

# Remove an image
docker rmi image_name:tag
```

### Container Management Commands
```bash
# Run a container
docker run image_name

# Run in interactive mode
docker run -it image_name

# Run in background (detached mode)
docker run -d --name container_name image_name

# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Stop a container
docker stop container_name_or_id

# Start a stopped container
docker start container_name_or_id

# Remove a container
docker rm container_name_or_id

# View container logs
docker logs container_name_or_id

# Follow logs in real-time
docker logs -f container_name_or_id
```

### Docker Compose Commands
```bash
# Start services defined in docker-compose.yml
docker compose up

# Start in background (detached mode)
docker compose up -d

# Stop all services
docker compose down

# View logs
docker compose logs

# View logs for specific service
docker compose logs service_name

# Rebuild images
docker compose up --build

# Remove containers, networks, and volumes
docker compose down -v
```

---

## What Happens At Each Step

### Build Phase
```
Dockerfile → docker build → Image stored locally
```

### Run Phase (Single container)
```
Image → docker run → Container created and executed
```

### Run Phase (Multiple containers)
```
docker-compose.yml → docker compose up → Multiple containers created and networked together
```

### Container Lifecycle
```
Created → Running → Stopped → Removed
```

---

## Tips for Beginners

1. **Always check status**: Use `docker ps` and `docker compose ps` to see what's running
2. **Follow logs**: Use `docker logs -f` to see what's happening in real-time
3. **Clean up regularly**: Remove unused containers and images to save space
4. **Port conflicts**: If a port is already in use, map to a different port: `-p 8000:5000`
5. **Volume mounts**: Use `-v` flag to mount local directories into containers for development
6. **Inspect objects**: Use `docker inspect` to see detailed info about any object
7. **Read error messages**: Docker errors are usually descriptive
8. **Use meaningful names**: Name your containers and images clearly with `--name` and `-t`

---

## Common Issues and Solutions

### Port already in use
```bash
# Use a different port
docker run -p 8000:5000 my_image

# Or find and stop the container using the port
netstat -ano | findstr :5000  # Windows
lsof -i :5000                 # Mac/Linux
```

### Container exits immediately
```bash
# Check logs to see why
docker logs container_name

# Run it interactively to debug
docker run -it my_image /bin/bash
```

### Can't connect to database from web app
```bash
# Verify both containers are running
docker compose ps

# Check if they can communicate
docker compose exec web_app ping db

# View logs for connection errors
docker compose logs web_app
```

### Database data disappeared
```bash
# If you used "docker compose down -v", volumes were removed
# Don't use -v if you want to keep data

# Better: Use named volumes in docker-compose.yml
```

---

## Learning Path Recommended Order

# Each of the project has README.md file which explains about the project and steps to run

1. **Start with**: Project 1 (my_first_app) - Learn basic build and run
2. **Then**: Project 2 (my_first_web_app) - Learn port mapping
3. **Then**: Project 3 (docker_compose) - Learn multi-container orchestration
4. **Finally**: Project 4 (web_mysql_app) - Understand database options

