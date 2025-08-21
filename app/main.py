from fastapi import FastAPI
from strawberry.asgi import GraphQL
from app.graphql_schema import schema
from app.config import connect_to_mongo, close_mongo_connection

app = FastAPI()

# GraphQL endpoint
graphql_app = GraphQL(schema)
app.add_route("/graphql", graphql_app)

@app.on_event("startup")
async def startup():
    await connect_to_mongo("mongodb://localhost:27017")

@app.on_event("shutdown")
async def shutdown():
    await close_mongo_connection()