
"""
NEXUS AI - ADVANCED TEXT INTELLIGENCE ENGINE
Day 10 | n8n + Python
Version: 2.0
Dependencies: Python Standard Library Only
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from collections import Counter
from datetime import datetime, timezone
from urllib.parse import urlparse
import json
import logging
import re
import math
import string
import time


# =====================================================
# CONFIGURATION
# =====================================================

HOST = "127.0.0.1"
PORT = 8766
MAX_REQUEST_SIZE = 1_000_000
WORDS_PER_MINUTE = 200

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

STOPWORDS = {
    "the", "is", "are", "was", "were", "a", "an",
    "and", "or", "but", "if", "then", "to", "of",
    "in", "on", "at", "for", "with", "from", "by",
    "this", "that", "it", "as", "be", "been", "being",
    "i", "you", "he", "she", "we", "they", "my",
    "your", "our", "their", "me", "his", "her",
    "have", "has", "had", "do", "does", "did",
    "will", "would", "can", "could", "should",
    "not", "so", "very", "just", "about", "into"
}

POSITIVE_WORDS = {
    "good", "great", "excellent", "happy", "success",
    "successful", "love", "amazing", "wonderful",
    "beautiful", "awesome", "positive", "enjoy",
    "improve", "best", "fantastic", "excited",
    "productive", "helpful", "perfect"
}

NEGATIVE_WORDS = {
    "bad", "poor", "terrible", "sad", "failure",
    "failed", "hate", "angry", "problem", "difficult",
    "worst", "negative", "error", "boring",
    "disappointed", "useless", "slow", "weak"
}


# =====================================================
# TEXT PROCESSING ENGINE
# =====================================================

class TextIntelligenceEngine:

    @staticmethod
    def clean_text(text):

        text = text.replace("\r\n", "\n")
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()

    @staticmethod
    def tokenize(text):

        return re.findall(
            r"\b[\w]+(?:['’][\w]+)?\b",
            text.lower(),
            flags=re.UNICODE
        )

    @staticmethod
    def count_syllables(word):

        word = word.lower()

        if len(word) <= 3:
            return 1

        word = re.sub(r"[^a-z]", "", word)

        groups = re.findall(r"[aeiouy]+", word)
        count = len(groups)

        if word.endswith("e") and count > 1:
            count -= 1

        if word.endswith("le") and len(word) > 2:
            if word[-3] not in "aeiouy":
                count += 1

        return max(1, count)

    @classmethod
    def readability(cls, words, sentences):

        if not words or not sentences:
            return {
                "flesch_reading_ease": None,
                "reading_level": "Insufficient text"
            }

        total_syllables = sum(
            cls.count_syllables(word) for word in words
        )

        score = (
            206.835
            - 1.015 * (len(words) / sentences)
            - 84.6 * (total_syllables / len(words))
        )

        score = round(score, 2)

        if score >= 90:
            level = "Very Easy"
        elif score >= 80:
            level = "Easy"
        elif score >= 70:
            level = "Fairly Easy"
        elif score >= 60:
            level = "Standard"
        elif score >= 50:
            level = "Fairly Difficult"
        elif score >= 30:
            level = "Difficult"
        else:
            level = "Very Difficult"

        return {
            "flesch_reading_ease": score,
            "reading_level": level
        }

    @staticmethod
    def extract_sentiment(words):

        positive = [
            word for word in words
            if word in POSITIVE_WORDS
        ]

        negative = [
            word for word in words
            if word in NEGATIVE_WORDS
        ]

        score = len(positive) - len(negative)

        if score > 0:
            label = "Positive"
        elif score < 0:
            label = "Negative"
        else:
            label = "Neutral"

        return {
            "label": label,
            "score": score,
            "positive_words": positive,
            "negative_words": negative
        }

    @staticmethod
    def extract_keywords(words, limit=10):

        filtered = [
            word for word in words
            if word not in STOPWORDS
            and len(word) > 2
        ]

        frequency = Counter(filtered)

        return [
            {
                "keyword": word,
                "frequency": count
            }
            for word, count in frequency.most_common(limit)
        ]

    @classmethod
    def analyze(cls, original_text):

        start_time = time.perf_counter()

        text = cls.clean_text(original_text)

        if not text:
            raise ValueError("Text cannot be empty.")

        words = cls.tokenize(text)

        if not words:
            raise ValueError("No valid words found.")

        sentences = [
            sentence for sentence in
            re.split(r"[.!?]+", text)
            if sentence.strip()
        ]

        paragraphs = [
            paragraph for paragraph in
            re.split(r"\n\s*\n", text)
            if paragraph.strip()
        ]

        word_frequency = Counter(words)

        common_words = [
            {
                "word": word,
                "count": count
            }
            for word, count in
            word_frequency.most_common(10)
        ]

        unique_words = len(set(words))

        reading_time = math.ceil(
            len(words) / WORDS_PER_MINUTE
        )

        result = {
            "status": "success",

            "metadata": {
                "engine": "NEXUS Text Intelligence",
                "version": "2.0",
                "generated_at": datetime.now(
                    timezone.utc
                ).isoformat()
            },

            "basic_statistics": {
                "total_words": len(words),
                "total_characters": len(text),
                "characters_without_spaces": len(
                    re.sub(r"\s", "", text)
                ),
                "total_sentences": len(sentences),
                "total_paragraphs": len(paragraphs),
                "unique_words": unique_words,
                "average_word_length": round(
                    sum(len(w) for w in words) / len(words),
                    2
                ),
                "lexical_diversity": round(
                    unique_words / len(words), 3
                )
            },

            "reading_analytics": {
                "estimated_reading_minutes": reading_time,
                **cls.readability(words, len(sentences))
            },

            "keyword_analysis": {
                "top_keywords": cls.extract_keywords(words),
                "most_common_words": common_words
            },

            "sentiment_analysis": cls.extract_sentiment(words),

            "text_preview": text[:250],

            "processing_time_ms": round(
                (time.perf_counter() - start_time) * 1000,
                3
            )
        }

        return result


# =====================================================
# HTTP API SERVER
# =====================================================

class NEXUSRequestHandler(BaseHTTPRequestHandler):

    server_version = "NEXUS-TextEngine/2.0"

    def send_json(self, status_code, data):

        response = json.dumps(
            data,
            ensure_ascii=False,
            indent=2
        ).encode("utf-8")

        self.send_response(status_code)

        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(response))
        )

        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):

        path = urlparse(self.path).path

        if path == "/health":

            self.send_json(200, {
                "status": "online",
                "service": "NEXUS Text Intelligence",
                "version": "2.0",
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat()
            })

        else:
            self.send_json(404, {
                "status": "error",
                "message": "Endpoint not found"
            })

    def do_POST(self):

        path = urlparse(self.path).path

        if path != "/analyze":
            self.send_json(404, {
                "status": "error",
                "message": "Invalid endpoint"
            })
            return

        try:

            content_type = self.headers.get(
                "Content-Type", ""
            )

            if "application/json" not in content_type.lower():
                self.send_json(415, {
                    "status": "error",
                    "message": "Content-Type must be application/json"
                })
                return

            length = int(
                self.headers.get("Content-Length", 0)
            )

            if length <= 0:
                self.send_json(400, {
                    "status": "error",
                    "message": "Request body is empty"
                })
                return

            if length > MAX_REQUEST_SIZE:
                self.send_json(413, {
                    "status": "error",
                    "message": "Text exceeds the 1 MB limit"
                })
                return

            raw_data = self.rfile.read(length)

            data = json.loads(raw_data.decode("utf-8"))

            if not isinstance(data, dict):
                raise ValueError("JSON body must be an object.")

            text = data.get("text", "")

            if not isinstance(text, str):
                raise ValueError("The text field must be a string.")

            result = TextIntelligenceEngine.analyze(text)

            logging.info(
                "Analysis completed: %s words",
                result["basic_statistics"]["total_words"]
            )

            self.send_json(200, result)

        except (ValueError, UnicodeDecodeError,
                json.JSONDecodeError) as error:

            self.send_json(400, {
                "status": "error",
                "message": str(error)
            })

        except Exception:

            logging.exception("Unexpected server error")

            self.send_json(500, {
                "status": "error",
                "message": "Internal server error"
            })

    def log_message(self, format, *args):

        logging.info(
            "%s - %s",
            self.address_string(),
            format % args
        )


# =====================================================
# SERVER STARTUP
# =====================================================

def main():

    server = ThreadingHTTPServer(
        (HOST, PORT),
        NEXUSRequestHandler
    )

    print("=" * 55)
    print("       NEXUS AI - TEXT INTELLIGENCE ENGINE")
    print("=" * 55)
    print("Status     : ONLINE")
    print(f"Host       : {HOST}")
    print(f"Port       : {PORT}")
    print(f"Health     : http://{HOST}:{PORT}/health")
    print(f"Analyze    : http://{HOST}:{PORT}/analyze")
    print("=" * 55)

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nShutting down NEXUS AI...")

    finally:
        server.server_close()
        print("Server stopped.")


if __name__ == "__main__":
    main()
