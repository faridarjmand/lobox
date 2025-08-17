import logging
from fastapi import FastAPI, HTTPException
import redis
import os

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger(__name__)

app = FastAPI()
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=int(os.getenv("REDIS_DB", 0))
)

@app.get("/")
def read_root():
    value = redis_client.get("example_key")
    if value is None:
        logger.warning("Key not found in Redis")
        raise HTTPException(status_code=404, detail="Key not found")
    logger.info("Key fetched successfully")
    return {"message": value.decode()}

@app.post("/write/{key}")
def write_to_redis(key: str, value: str):
    redis_client.set(key, value)
    logger.info("Key '%s' set to '%s'", key, value)
    return {"message": f"Key '{key}' set to '{value}'"}
