
# Simulates infrastructure metrics.

import random
import pandas as pd

def generate_metrics():

    services = [
        "payments-api",
        "auth-service",
        "user-service",
        "orders-db",
        "cache-redis"
    ]

    data = []

    for s in services:

        cpu = random.randint(20,95)
        mem = random.randint(30,90)
        latency = random.randint(20,400)

        data.append({
            "service": s,
            "cpu": cpu,
            "memory": mem,
            "latency": latency
        })

    return pd.DataFrame(data)