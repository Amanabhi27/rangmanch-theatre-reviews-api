from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_tables
from routes.reviews import router as reviews_router




@asynccontextmanager
async def lifespan(app: FastAPI):
    """lifespan function to create tables on startup"""
    create_tables()
    yield
    #shutdown code can be added here if needed
    print("Application shutdown complete.")

app=FastAPI(
    title="Rangmanch",
    description="A simple review API for Rangmanch",
    lifespan=lifespan
)
app.include_router(reviews_router)

@app.get("/")
def root():
    return {"message": "Welcome to Rangmanch API!"}