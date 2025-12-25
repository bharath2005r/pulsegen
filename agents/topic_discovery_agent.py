import re

class TopicDiscoveryAgent:
    def __init__(self):
        pass

    def extract_topics(self, reviews):
        topics = []

        keywords = {
            "delivery": "delivery issue",
            "late": "delivery delay",
            "rude": "delivery partner rude",
            "cold": "food quality issue",
            "stale": "food quality issue",
            "crash": "app crash",
            "bug": "app bug",
            "payment": "payment issue",
            "refund": "refund issue"
        }

        for review in reviews:
            text = review.lower()
            for word, topic in keywords.items():
                if word in text:
                    topics.append(topic)

        # High recall → allow duplicates (Phase 3 will clean)
        return list(set(topics))
