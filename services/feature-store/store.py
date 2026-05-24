import redis

r = redis.Redis(host='localhost', port=6379)

r.set("user_1_avg_amount", 500)

print(r.get("user_1_avg_amount"))
