import os
import json
import logging
from datetime import datetime
from typing import List, Dict
from pathlib import Path

logger = logging.getLogger(__name__)

class QueryLogger:
    def __init__(self):
        self.logs_dir = Path("logs")
        self.logs_dir.mkdir(exist_ok=True)
        self.logs_file = self.logs_dir / "queries.jsonl"
        
    def log_query(self, query: str, session_id: str = None):
        """Log a user query"""
        try:
            log_entry = {
                "timestamp": datetime.now().isoformat(),
                "query": query,
                "session_id": session_id
            }
            
            with open(self.logs_file, "a") as f:
                f.write(json.dumps(log_entry) + "\n")
                
        except Exception as e:
            logger.error(f"Error logging query: {str(e)}")
    
    def get_stats(self) -> Dict:
        """Get basic statistics"""
        try:
            queries = self._load_queries()
            
            if not queries:
                return {
                    "total_queries": 0,
                    "unique_sessions": 0,
                    "queries_today": 0,
                    "most_common_queries": []
                }
            
            # Basic stats
            total_queries = len(queries)
            unique_sessions = len(set(q.get("session_id") for q in queries if q.get("session_id")))
            
            # Queries today
            today = datetime.now().date()
            queries_today = sum(1 for q in queries 
                              if datetime.fromisoformat(q["timestamp"]).date() == today)
            
            # Most common queries (top 5)
            query_counts = {}
            for q in queries:
                query_text = q["query"].lower().strip()
                query_counts[query_text] = query_counts.get(query_text, 0) + 1
            
            most_common = sorted(query_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            
            return {
                "total_queries": total_queries,
                "unique_sessions": unique_sessions,
                "queries_today": queries_today,
                "most_common_queries": [{"query": q, "count": c} for q, c in most_common]
            }
            
        except Exception as e:
            logger.error(f"Error getting stats: {str(e)}")
            return {
                "total_queries": 0,
                "unique_sessions": 0,
                "queries_today": 0,
                "most_common_queries": []
            }
    
    def get_recent_queries(self, limit: int = 50) -> List[Dict]:
        """Get recent queries"""
        try:
            queries = self._load_queries()
            return queries[-limit:] if len(queries) > limit else queries
        except Exception as e:
            logger.error(f"Error getting recent queries: {str(e)}")
            return []
    
    def _load_queries(self) -> List[Dict]:
        """Load all queries from log file"""
        queries = []
        
        if not self.logs_file.exists():
            return queries
        
        try:
            with open(self.logs_file, "r") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        queries.append(json.loads(line))
        except Exception as e:
            logger.error(f"Error loading queries: {str(e)}")
        
        return queries