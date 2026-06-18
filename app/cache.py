import json
import redis
from app.settings import settings

client = redis.Redis.from_url(settings.redis_url, decode_responses=True)


def get_cache(key):
    value = client.get(key)
    if not value:
        return None
    return json.loads(value)


def set_cache(key, value, seconds=300):
    client.setex(key, seconds, json.dumps(value, default=str))