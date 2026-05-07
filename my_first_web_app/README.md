## Project 2: my_first_web_app

### What it does
A Flask web application that serves a simple greeting at `localhost:5000`.

### Step-by-Step Commands

**Step 1: Navigate to project directory**
```bash
cd Projects/my_first_web_app
```

**Step 2: Build the Docker image**
```bash
docker build -t my_first_web_app:latest .

# This image will have Flask installed from pyproject.toml
```

**Step 3: Run the container with port mapping**
```bash
# Run and map port 5000 from container to your computer
docker run -d -p 5000:5000 --name web_app_container my_first_web_app:latest

# Explanation:
# -d = detached mode (run in background)
# -p 5000:5000 = map port 5000 container to port 5000 on your machine
# --name = give the container a friendly name
```

**Step 4: Test the web app**
```bash
# Option 1: Use curl (if available)
curl http://localhost:5000/

# Option 2: Open browser and go to
http://localhost:5000/

# You should see: "Hello Chetta manishi... "
```

**Step 5: View container logs**
```bash
# See what the Flask app is doing
docker logs -f web_app_container

# You'll see requests to the endpoint in real-time
# Press Ctrl+C to stop following logs
```

**Step 6: Inspect the running container**
```bash
# See details about the container
docker inspect web_app_container

# Or check resource usage
docker stats web_app_container
```

**Step 7: Stop the container**
```bash
# Stop the running container
docker stop web_app_container

# Verify it stopped
docker ps  # Container should not appear
docker ps -a  # Container should appear with "Exited" status
```

**Step 8: Restart the container**
```bash
# Start it again without rebuilding
docker start web_app_container

# Or run it fresh
docker run -d -p 5000:5000 --name web_app my_first_web_app:latest
```

**Step 9: Clean up**
```bash
# Stop container
docker stop web_app_container

# Remove container
docker rm web_app_container

# Remove image
docker rmi my_first_web_app:latest
```

### Learning Points
- `-p` flag maps ports between container and host machine
- `-d` flag runs container in background
- Flask app is accessible on the host at localhost:5000
- `docker logs` helps debug what's happening inside
