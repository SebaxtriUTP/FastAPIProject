# 🚀 FastAPI with GraphQL and MongoDB: A Complete Guide

A **modern backend application** built with **FastAPI**, **GraphQL (Strawberry)**, and **MongoDB**, featuring a clean architecture and comprehensive setup guide.

---

## ✨ Features

- **FastAPI** for high-performance REST APIs
- **GraphQL API** with Strawberry for flexible data querying
- **MongoDB** with Motor async driver for database operations
- **Clean, modular architecture** with separate concerns
- **Type-safe GraphQL schema** with automatic validation
- **Async/await support** throughout the stack
- **Easy-to-use MongoDB management** with Docker

---

## 🛠 Tech Stack

- **Backend Framework:** FastAPI
- **GraphQL:** Strawberry GraphQL
- **Database:** MongoDB with Motor (async driver)
- **Validation:** Pydantic models
- **Server:** Uvicorn
- **Containerization:** Docker
- **Python Version:** 3.8+

---

## 📁 Project Structure

```
FastAPIProject/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # MongoDB configuration
│   ├── models.py            # Pydantic models
│   ├── graphql_schema.py    # GraphQL types and schema
│   └── resolvers.py         # GraphQL resolvers
├── requirements.txt          # Python dependencies
├── mongodb.sh               # MongoDB Docker management script
├── test_main.http           # HTTP test requests
└── README.md                # This file
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Docker (for MongoDB)
- Git

### 1. Clone and Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd FastAPIProject

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Start MongoDB with Docker

```bash
# Make the MongoDB script executable
chmod +x mongodb.sh

# Start MongoDB
./mongodb.sh start

# Verify MongoDB is running
./mongodb.sh status
```

**Alternative MongoDB commands:**
```bash
# Manual Docker commands
sudo docker run -d --name mongodb -p 27017:27017 mongo:latest
sudo docker ps  # Verify it's running
```

### 3. Run the Application

```bash
# Start FastAPI server
uvicorn app.main:app --reload

# The application will be available at:
# - FastAPI: http://localhost:8000
# - GraphQL: http://localhost:8000/graphql
# - API Docs: http://localhost:8000/docs
```

---

## 🗄️ MongoDB Management

### Using the Management Script

```bash
# Start MongoDB
./mongodb.sh start

# Check status
./mongodb.sh status

# View logs
./mongodb.sh logs

# Connect to MongoDB shell
./mongodb.sh shell

# Stop and remove container
./mongodb.sh stop

# Restart container
./mongodb.sh restart
```

### Manual MongoDB Operations

```bash
# Connect to MongoDB shell
sudo docker exec -it mongodb mongosh

# Create database and test data
use fastapi_project
db.users.insertOne({name: "Test User", email: "test@example.com", age: 25})
db.users.find()
exit
```

---

## 🔍 Testing the API

### GraphQL Queries

**Get all users:**
```graphql
query {
  users {
    id
    name
    email
    age
  }
}
```

**Create a new user:**
```graphql
mutation {
  create_user(input: {
    name: "John Doe"
    email: "john@example.com"
    age: 30
  }) {
    id
    name
    email
    age
  }
}
```

### Using the Test File

The `test_main.http` file contains pre-configured HTTP requests for testing:
- Use with VS Code REST Client extension
- Or import to Postman/Insomnia

---

## 🏗️ Architecture Overview

### GraphQL Schema (`graphql_schema.py`)
- Defines GraphQL types (`UserType`, `UserInput`)
- Maps resolvers to queries and mutations
- Creates the main schema

### Resolvers (`resolvers.py`)
- Implements business logic
- Connects to MongoDB
- Converts data between MongoDB and GraphQL types

### Configuration (`config.py`)
- MongoDB connection management
- Database settings
- Connection lifecycle management

### Models (`models.py`)
- Pydantic models for data validation
- MongoDB ObjectId handling
- Data serialization

---

## 🔧 Configuration

### MongoDB Settings

The application connects to MongoDB on `localhost:27017` by default. To change:

1. **Modify `app/config.py`:**
```python
class MongoDB:
    client: AsyncIOMotorClient = None
    database_name: str = "your_database_name"  # Change this
```

2. **Update connection in `app/main.py`:**
```python
await connect_to_mongo("mongodb://your_host:27017")
```

### Environment Variables

Create a `.env` file for custom configurations:
```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=fastapi_project
```

---

## 🐛 Troubleshooting

### Common Issues

**Docker not running:**
```bash
sudo systemctl start docker
sudo systemctl enable docker
```

**Permission denied with Docker:**
```bash
sudo usermod -aG docker $USER
newgrp docker  # Or log out and back in
```

**MongoDB connection failed:**
- Verify MongoDB container is running: `./mongodb.sh status`
- Check logs: `./mongodb.sh logs`
- Ensure port 27017 is not blocked

**Import errors:**
- Verify virtual environment is activated
- Check all dependencies are installed: `pip list`

---

## 📚 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/docs` | Interactive API documentation |
| GET | `/redoc` | Alternative API documentation |
| POST | `/graphql` | GraphQL endpoint |

---

## 🧪 Development

### Adding New GraphQL Types

1. **Define the type in `graphql_schema.py`:**
```python
@strawberry.type
class NewType:
    id: str
    field: str
```

2. **Create resolver in `resolvers.py`:**
```python
async def get_new_items() -> list[NewType]:
    # Implementation here
    pass
```

3. **Add to schema:**
```python
@strawberry.type
class Query:
    new_items: List[NewType] = strawberry.field(resolver=get_new_items)
```

### Code Style

- Use type hints throughout
- Follow async/await patterns
- Keep resolvers focused and simple
- Use meaningful variable names

---

## 📦 Deployment

### Production Considerations

- Use environment variables for configuration
- Set up proper MongoDB authentication
- Configure CORS settings
- Use production ASGI server (Gunicorn + Uvicorn)
- Set up logging and monitoring

### Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# Or build custom image
docker build -t fastapi-graphql .
docker run -p 8000:8000 fastapi-graphql
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- FastAPI team for the excellent framework
- Strawberry GraphQL for Python GraphQL support
- MongoDB team for the database
- The open-source community

---

**Happy coding! 🎉**
