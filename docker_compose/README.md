## Project 3: docker_compose (PostgreSQL)

### What it does
A multi-container application with:
- PostgreSQL database running in one container
- Flask web app running in another container
- Both communicate with each other to manage city data

### Step-by-Step Commands

**Step 1: Navigate to project directory**
```bash
cd Projects/docker_compose
```

**Step 2: View the docker-compose.yml**
```bash
# Look at the configuration
cat docker-compose.yml

# This file defines:
# - my_pgs_db: PostgreSQL service
# - my_web_app: Flask web app service
```

**Step 3: Start both services**
```bash
# Build images (if needed) and start containers
docker compose up

# See verbose output showing both services starting
# PostgreSQL initializes with the init.sql script
# Flask app starts and connects to database

# Stop with Ctrl+C
```

**Step 4: Start in background**
```bash
# Run in detached mode
docker compose up -d

# Containers run in background, you get control back
```

**Step 5: Check status of services**
```bash
# List running services
docker compose ps

# You should see:
# - my_pgs_db (PostgreSQL running)
# - my_web_app (Flask app running)
```

**Step 6: Test the web application**
```bash
# Open browser and go to
http://localhost:5000/

# You should see a form to insert city data
# And a table showing existing records (initially empty)
```

**Step 7: View logs for debugging**
```bash
# See logs from all services
docker compose logs

# Follow logs in real-time
docker compose logs -f

# See logs from specific service
docker compose logs my_pgs_db
docker compose logs my_web_app

# Press Ctrl+C to stop
```

**Step 8: Access the database directly**
```bash
# Connect to PostgreSQL container
docker compose exec my_pgs_db psql -U postgres -d my_pgs_db

# Now you're in PostgreSQL interactive shell:
\dt                           # List tables
SELECT * FROM city;           # View all city records
\q                            # Exit PostgreSQL
```

**Step 9: Execute commands in containers**
```bash
# Run a command in Flask app container
docker compose exec my_web_app python --version

# Run interactive shell in database container
docker compose exec my_pgs_db bash
# Now explore the container filesystem
ls -la
exit
```

**Step 10: View service health**
```bash
# Check if PostgreSQL is healthy
docker compose ps

# Status should show "healthy" for database
# (Based on the health check configuration)
```

**Step 11: Test data insertion**
```bash
# Using curl to submit data to the Flask app
# First, get the form by making a POST request

# Method 1: Use curl to submit city data
curl -X POST http://localhost:5000/submit \
  -d "city=Paris&country=France&population=2161000"

# Then refresh browser or use curl to GET
curl http://localhost:5000/

# You should see the city data you just inserted
```

**Step 12: Rebuild images if code changed**
```bash
# Rebuild without stopping
docker compose up --build

# Or rebuild in background
docker compose up -d --build
```

**Step 13: Stop services**
```bash
# Stop all services (containers remain)
docker compose stop

# Start them again
docker compose start
```

**Step 14: Complete cleanup**
```bash
# Stop and remove containers
docker compose down

# Remove containers, networks, AND volumes (database data)
docker compose down -v

# This completely resets everything
```

### Learning Points
- `docker-compose.yml` defines multiple interconnected services
- Services can communicate using their service names
- PostgreSQL persists data in a volume
- `docker compose exec` runs commands in specific containers
- Health checks ensure services are ready before use