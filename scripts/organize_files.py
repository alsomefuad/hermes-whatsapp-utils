#!/usr/bin/env python3
"""
Hermes WhatsApp Utils - File Organizer
Mengorganisir file riset & analisis berdasarkan topik & user
"""

import json
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import difflib

REPO_ROOT = Path(__file__).parent.parent
RESEARCH_DIR = REPO_ROOT / "research"
ANALYSIS_DIR = REPO_ROOT / "analysis"
USERS_DIR = REPO_ROOT / "users"
PROFILES_FILE = USERS_DIR / "profiles.json"
HISTORY_FILE = USERS_DIR / "history.json"


class FileOrganizer:
    def __init__(self):
        self.profiles = self._load_json(PROFILES_FILE) or {"users": {}, "topic_keywords": {}, "similarity_threshold": 0.6}
        self.history = self._load_json(HISTORY_FILE) or {"interactions": []}
        self.topic_keywords = self.profiles.get("topic_keywords", {})
        self.threshold = self.profiles.get("similarity_threshold", 0.6)

    def _load_json(self, path: Path) -> Optional[dict]:
        if path.exists():
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        return None

    def _save_json(self, path: Path, data: dict):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def _slugify(self, text: str) -> str:
        """Convert text to URL-safe slug"""
        text = text.lower()
        text = re.sub(r'[^\w\s-]', '', text)
        text = re.sub(r'[\s_-]+', '-', text)
        text = re.sub(r'^-+|-+$', '', text)
        return text[:50]

    def _detect_topic(self, query: str) -> Optional[str]:
        """Detect research topic from query using keywords"""
        query_lower = query.lower()
        best_match = None
        best_score = 0

        for topic, keywords in self.topic_keywords.items():
            for kw in keywords:
                if kw.lower() in query_lower:
                    # Simple scoring: longer keyword = higher score
                    score = len(kw)
                    if score > best_score:
                        best_score = score
                        best_match = topic

        # Fuzzy match on topic names
        if not best_match:
            topics = list(self.topic_keywords.keys())
            matches = difflib.get_close_matches(query_lower, topics, n=1, cutoff=self.threshold)
            if matches:
                best_match = matches[0]

        return best_match

    def _find_existing_research_dir(self, topic: str) -> Optional[Path]:
        """Find existing research directory for topic"""
        if not RESEARCH_DIR.exists():
            return None

        # Exact match
        exact = RESEARCH_DIR / topic
        if exact.exists() and exact.is_dir():
            return exact

        # Fuzzy match on directory names
        dirs = [d for d in RESEARCH_DIR.iterdir() if d.is_dir()]
        matches = difflib.get_close_matches(topic, [d.name for d in dirs], n=1, cutoff=0.7)
        if matches:
            return RESEARCH_DIR / matches[0]

        return None

    def save_research(self, user_id: str, query: str, content: str, title: str = "") -> Tuple[Path, str]:
        """
        Save research content to appropriate topic folder
        Returns: (file_path, github_url)
        """
        topic = self._detect_topic(query)

        if not topic:
            # Create new topic from query
            topic = self._slugify(query[:30])
            if topic not in self.topic_keywords:
                self.topic_keywords[topic] = [topic]
                self.profiles["topic_keywords"] = self.topic_keywords
                self._save_json(PROFILES_FILE, self.profiles)

        # Find or create research directory
        research_dir = self._find_existing_research_dir(topic)
        if not research_dir:
            research_dir = RESEARCH_DIR / topic
            research_dir.mkdir(parents=True, exist_ok=True)

        # Generate filename
        date_str = datetime.now().strftime("%Y-%m-%d")
        if not title:
            # Extract title from query
            title = self._slugify(query[:40])
        filename = f"{date_str}_{title}.md"
        file_path = research_dir / filename

        # Prepare content with metadata
        full_content = f"""# {title.replace('-', ' ').title()}

**Topik:** {topic}  
**User:** {user_id}  
**Tanggal:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  
**Query Asli:** {query}

---

{content}

---

*File ini dibuat otomatis oleh Hermes WhatsApp Bot*
*Link GitHub: https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/research/{topic}/{filename}*
"""

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_content)

        # Update user profile
        self._update_user_profile(user_id, topic, "research")

        # Log interaction
        self._log_interaction(user_id, "research", topic, str(file_path), query)

        github_url = f"https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/research/{topic}/{filename}"
        return file_path, github_url

    def save_analysis(self, user_id: str, query: str, content: str, title: str = "") -> Tuple[Path, str]:
        """
        Save analysis content to user's analysis folder
        Returns: (file_path, github_url)
        """
        user_dir = ANALYSIS_DIR / f"user_{user_id}"
        user_dir.mkdir(parents=True, exist_ok=True)

        date_str = datetime.now().strftime("%Y-%m-%d")
        if not title:
            title = self._slugify(query[:40])
        filename = f"{date_str}_{title}.md"
        file_path = user_dir / filename

        full_content = f"""# {title.replace('-', ' ').title()}

**User:** {user_id}  
**Tanggal:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  
**Query:** {query}

---

{content}

---

*File ini dibuat otomatis oleh Hermes WhatsApp Bot*
*Link GitHub: https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/analysis/user_{user_id}/{filename}*
"""

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_content)

        self._update_user_profile(user_id, "", "analysis")
        self._log_interaction(user_id, "analysis", "", str(file_path), query)

        github_url = f"https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/analysis/user_{user_id}/{filename}"
        return file_path, github_url

    def _update_user_profile(self, user_id: str, topic: str, type_: str):
        """Update user profile with new interaction"""
        if user_id not in self.profiles["users"]:
            self.profiles["users"][user_id] = {
                "name": f"User {user_id[-4:]}",
                "first_seen": datetime.now().strftime("%Y-%m-%d"),
                "last_active": datetime.now().strftime("%Y-%m-%d"),
                "preferred_topics": [],
                "research_count": 0,
                "analysis_count": 0,
                "language": "id",
                "timezone": "Asia/Jakarta"
            }

        user = self.profiles["users"][user_id]
        user["last_active"] = datetime.now().strftime("%Y-%m-%d")

        if type_ == "research":
            user["research_count"] += 1
            if topic and topic not in user["preferred_topics"]:
                user["preferred_topics"].append(topic)
        elif type_ == "analysis":
            user["analysis_count"] += 1

        self._save_json(PROFILES_FILE, self.profiles)

    def _log_interaction(self, user_id: str, type_: str, topic: str, file_path: str, query: str):
        """Log interaction to history"""
        self.history["interactions"].append({
            "user_id": user_id,
            "type": type_,
            "topic": topic,
            "file": file_path,
            "query": query,
            "timestamp": datetime.now().isoformat()
        })
        # Keep only last 1000 interactions
        if len(self.history["interactions"]) > 1000:
            self.history["interactions"] = self.history["interactions"][-1000:]
        self._save_json(HISTORY_FILE, self.history)

    def get_user_topics(self, user_id: str) -> List[str]:
        """Get user's preferred topics"""
        user = self.profiles["users"].get(user_id, {})
        return user.get("preferred_topics", [])

    def get_research_files(self, topic: str) -> List[Path]:
        """Get all research files for a topic"""
        research_dir = self._find_existing_research_dir(topic)
        if research_dir and research_dir.exists():
            return sorted(research_dir.glob("*.md"))
        return []

    def get_user_analysis_files(self, user_id: str) -> List[Path]:
        """Get all analysis files for a user"""
        user_dir = ANALYSIS_DIR / f"user_{user_id}"
        if user_dir.exists():
            return sorted(user_dir.glob("*.md"))
        return []


def main():
    """CLI interface for testing"""
    import sys

    organizer = FileOrganizer()

    if len(sys.argv) < 3:
        print("Usage: python organize.py <research|analysis> <user_id> <query> [content]")
        return

    type_ = sys.argv[1]
    user_id = sys.argv[2]
    query = sys.argv[3]
    content = sys.argv[4] if len(sys.argv) > 4 else "Konten akan diisi oleh bot."

    if type_ == "research":
        path, url = organizer.save_research(user_id, query, content)
    elif type_ == "analysis":
        path, url = organizer.save_analysis(user_id, query, content)
    else:
        print("Type must be 'research' or 'analysis'")
        return

    print(f"Saved to: {path}")
    print(f"GitHub URL: {url}")


if __name__ == "__main__":
    main()