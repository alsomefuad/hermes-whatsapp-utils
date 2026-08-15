#!/usr/bin/env python3
"""
Hermes WhatsApp Bot - Research & Analysis Handler
Digunakan oleh bot untuk menyimpan riset & analisis ke GitHub repo
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.organize_files import FileOrganizer


def handle_user_message(user_id: str, message: str) -> dict:
    """
    Main handler untuk pesan user WhatsApp
    Returns dict dengan action, response, github_url
    """
    organizer = FileOrganizer()
    
    # Detect intent: research vs analysis
    is_research = _detect_research_intent(message)
    
    if is_research:
        # Save as research
        file_path, github_url = organizer.save_research(user_id, message, 
            "Konten riset akan diisi oleh AI agent setelah memproses query.")
        action = "research_saved"
        response = f"☕ Riset topik **{_extract_topic(message)}** disimpan!\n\n📄 Lihat di GitHub: {github_url}"
    else:
        # Save as analysis
        file_path, github_url = organizer.save_analysis(user_id, message,
            "Konten analisis akan diisi oleh AI agent setelah memproses query.")
        action = "analysis_saved"
        response = f"📊 Analisis cepat disimpan!\n\n📄 Lihat di GitHub: {github_url}"
    
    return {
        "action": action,
        "response": response,
        "github_url": github_url,
        "file_path": str(file_path)
    }


def _detect_research_intent(message: str) -> bool:
    """Detect apakah user meminta riset mendalam"""
    research_keywords = [
        "riset", "research", "kaji", "selidiki", "teliti", 
        "buatkan riset", "tolong riset", "lakukan riset",
        "studi", "kajian", "analisis mendalam", "deep research",
        "investigasi", "eksplorasi", "survei", "survey"
    ]
    message_lower = message.lower()
    return any(kw in message_lower for kw in research_keywords)


def _extract_topic(message: str) -> str:
    """Extract topic from message for display"""
    # Simple extraction - first few words after research keyword
    words = message.split()
    for i, w in enumerate(words):
        if w.lower() in ["riset", "research", "tentang", "tentang", "untuk"]:
            if i + 1 < len(words):
                return " ".join(words[i+1:i+5])
    return message[:40]


def save_research_content(user_id: str, query: str, content: str, title: str = "") -> dict:
    """Save completed research content"""
    organizer = FileOrganizer()
    file_path, github_url = organizer.save_research(user_id, query, content, title)
    return {
        "file_path": str(file_path),
        "github_url": github_url,
        "success": True
    }


def save_analysis_content(user_id: str, query: str, content: str, title: str = "") -> dict:
    """Save completed analysis content"""
    organizer = FileOrganizer()
    file_path, github_url = organizer.save_analysis(user_id, query, content, title)
    return {
        "file_path": str(file_path),
        "github_url": github_url,
        "success": True
    }


def get_user_history(user_id: str) -> dict:
    """Get user's research & analysis history"""
    organizer = FileOrganizer()
    return {
        "preferred_topics": organizer.get_user_topics(user_id),
        "research_files": [str(p) for p in organizer.get_research_files("")],  # All topics
        "analysis_files": [str(p) for p in organizer.get_user_analysis_files(user_id)]
    }


if __name__ == "__main__":
    # Test
    if len(sys.argv) >= 3:
        user_id = sys.argv[1]
        message = " ".join(sys.argv[2:])
        result = handle_user_message(user_id, message)
        print(json.dumps(result, indent=2, ensure_ascii=False))