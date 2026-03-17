# Simulated AI investigation engine.

import random

causes = [
("Memory leak", "Restart service"),
("Database lock contention", "Restart DB instance"),
("Disk saturation", "Clean old logs"),
("Runaway cron job", "Kill process")
]

def investigate():

    cause, fix = random.choice(causes)

    return {
        "root_cause": cause,
        "confidence": random.randint(70,95),
        "remediation": fix
    }