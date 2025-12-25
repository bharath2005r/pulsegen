from difflib import SequenceMatcher

class TopicNormalizationAgent:
    def __init__(self):
        self.canonical_topics = {}

    def similarity(self, a, b):
        return SequenceMatcher(None, a.lower(), b.lower()).ratio()

    def normalize(self, raw_topics):
        normalized = []

        for topic in raw_topics:
            matched = False

            for canonical in self.canonical_topics:
                if self.similarity(topic, canonical) > 0.6:
                    normalized.append(canonical)
                    matched = True
                    break

            if not matched:
                self.canonical_topics[topic] = []
                normalized.append(topic)

        return normalized
