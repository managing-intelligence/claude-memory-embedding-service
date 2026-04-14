#!/usr/bin/env python3
"""
Embedding Pipeline for Context Bloat Prevention Phase 2
Indexes Tier 3 memory, agents, and Obsidian vault into Qdrant
"""

import os
import sys
import json
import re
import hashlib
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any
import requests

# Configuration
QDRANT_HOST = "http://localhost:6333"
COLLECTIONS = {
    "tier3-memory": "Tier 3 global memory files",
    "agent-skills": "Agent definitions and skills",
    "obsidian-vault": "Obsidian vault markdown documentation"
}

# Directories to index
DIRS_TO_INDEX = {
    "tier3-memory": Path("C:/Users/danch/.claude/memory"),
    "agent-skills": Path("C:/Users/danch/.claude/agents"),
    "obsidian-vault": Path("C:/Users/danch/Documents/Claude-Control-Plane")
}

# State tracking
MANIFEST_FILE = Path("C:/Users/danch/.claude/infrastructure/embed-manifest.json")
LOG_FILE = Path("C:/Users/danch/.claude/infrastructure/embed-log.jsonl")
VECTOR_SIZE = 384  # all-MiniLM-L6-v2 output dimension


class EmbeddingPipeline:
    def __init__(self):
        self.manifest = self._load_manifest()
        self.session = requests.Session()

    def _load_manifest(self):
        """Load or create embed manifest"""
        if MANIFEST_FILE.exists():
            with open(MANIFEST_FILE, 'r') as f:
                return json.load(f)
        return {"files": {}, "last_updated": None}

    def _save_manifest(self):
        """Save embed manifest"""
        self.manifest["last_updated"] = datetime.now().isoformat()
        with open(MANIFEST_FILE, 'w') as f:
            json.dump(self.manifest, f, indent=2)

    def _log_run(self, log_entry: Dict[str, Any]):
        """Log embedding run"""
        with open(LOG_FILE, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')

    def _file_hash(self, filepath: Path) -> str:
        """Calculate file hash for change detection"""
        with open(filepath, 'rb') as f:
            return hashlib.md5(f.read()).hexdigest()

    def _chunk_markdown(self, content: str, filepath: str, max_tokens: int = 512) -> List[Dict[str, Any]]:
        """Split markdown file into chunks at H2 boundaries"""
        chunks = []
        current_chunk = []
        current_tokens = 0
        chunk_index = 0

        lines = content.split('\n')
        for line in lines:
            # Estimate tokens (roughly 4 chars per token)
            line_tokens = len(line) // 4 + 1

            # Start new chunk at H2 or if exceeding max tokens
            if (line.startswith('## ') or line.startswith('### ')) and current_chunk:
                chunk_text = '\n'.join(current_chunk)
                chunks.append({
                    "text": chunk_text,
                    "file_path": str(filepath),
                    "chunk_index": chunk_index,
                    "category": self._categorize_file(filepath),
                    "importance": self._get_importance_tag(filepath),
                    "last_modified": datetime.fromtimestamp(filepath.stat().st_mtime).isoformat()
                })
                current_chunk = [line]
                current_tokens = line_tokens
                chunk_index += 1
            else:
                current_chunk.append(line)
                current_tokens += line_tokens

                # Also chunk if exceeding max tokens
                if current_tokens >= max_tokens:
                    if current_chunk:
                        chunk_text = '\n'.join(current_chunk)
                        chunks.append({
                            "text": chunk_text,
                            "file_path": str(filepath),
                            "chunk_index": chunk_index,
                            "category": self._categorize_file(filepath),
                            "importance": self._get_importance_tag(filepath),
                            "last_modified": datetime.fromtimestamp(filepath.stat().st_mtime).isoformat()
                        })
                        current_chunk = []
                        current_tokens = 0
                        chunk_index += 1

        # Final chunk
        if current_chunk:
            chunk_text = '\n'.join(current_chunk)
            chunks.append({
                "text": chunk_text,
                "file_path": str(filepath),
                "chunk_index": chunk_index,
                "category": self._categorize_file(filepath),
                "importance": self._get_importance_tag(filepath),
                "last_modified": datetime.fromtimestamp(filepath.stat().st_mtime).isoformat()
            })

        return chunks

    def _categorize_file(self, filepath) -> str:
        """Categorize file by type"""
        name = filepath.name
        if 'memory' in str(filepath):
            return "global-memory"
        elif 'agent' in str(filepath) or 'skill' in str(filepath):
            return "agent-skill"
        elif 'trading' in name.lower() or 'crypto' in name.lower():
            return "trading"
        elif 'docker' in name.lower() or 'infra' in name.lower():
            return "infrastructure"
        else:
            return "general"

    def _get_importance_tag(self, filepath) -> str:
        """Get importance tag from file metadata"""
        try:
            with open(filepath, 'r') as f:
                content = f.read(500)
                if 'CRITICAL' in content:
                    return "CRITICAL"
                elif 'HIGH' in content:
                    return "HIGH"
                elif 'MEDIUM' in content:
                    return "MEDIUM"
        except:
            pass
        return "GENERAL"

    def _load_model(self):
        """Lazy-load the sentence-transformers model"""
        if not hasattr(self, '_model'):
            from sentence_transformers import SentenceTransformer
            print("[INFO] Loading sentence-transformers model (all-MiniLM-L6-v2)...")
            self._model = SentenceTransformer('all-MiniLM-L6-v2')
            print("[INFO] Model loaded.")
        return self._model

    def _get_embedding(self, text: str) -> List[float]:
        """Get real semantic embedding using sentence-transformers"""
        model = self._load_model()
        embedding = model.encode(text, normalize_embeddings=True)
        return embedding.tolist()

    def _ensure_collection(self, collection_name: str):
        """Create collection if it doesn't exist"""
        response = self.session.get(f"{QDRANT_HOST}/collections/{collection_name}")
        if response.status_code != 200:
            # Create collection
            payload = {
                "vectors": {
                    "size": VECTOR_SIZE,
                    "distance": "Cosine"
                }
            }
            self.session.put(
                f"{QDRANT_HOST}/collections/{collection_name}",
                json=payload
            )

    def _upsert_chunk(self, collection_name: str, chunk: Dict[str, Any], embedding: List[float]):
        """Upsert chunk to Qdrant"""
        chunk_id = hash(chunk["file_path"] + str(chunk["chunk_index"])) % (2**31)

        payload = {
            "points": [
                {
                    "id": chunk_id,
                    "vector": embedding,
                    "payload": {
                        "file_path": chunk["file_path"],
                        "chunk_index": chunk["chunk_index"],
                        "category": chunk["category"],
                        "importance": chunk["importance"],
                        "last_modified": chunk["last_modified"],
                        "text": chunk["text"]
                    }
                }
            ]
        }

        self.session.put(
            f"{QDRANT_HOST}/collections/{collection_name}/points",
            json=payload
        )

    def run(self):
        """Execute embedding pipeline"""
        start_time = datetime.now()
        stats = {
            "timestamp": start_time.isoformat(),
            "collections_processed": 0,
            "files_processed": 0,
            "chunks_created": 0,
            "tokens_embedded": 0,
            "errors": [],
            "duration_seconds": 0
        }

        try:
            # Ensure all collections exist
            for collection_name in COLLECTIONS:
                self._ensure_collection(collection_name)

            # Process each collection
            for collection_name, collection_dir in DIRS_TO_INDEX.items():
                if not collection_dir.exists():
                    stats["errors"].append(f"Directory not found: {collection_dir}")
                    continue

                markdown_files = list(collection_dir.glob("**/*.md"))
                for filepath in markdown_files:
                    try:
                        # Check if file has changed
                        file_hash = self._file_hash(filepath)
                        manifest_entry = self.manifest["files"].get(str(filepath), {})

                        if manifest_entry.get("hash") == file_hash:
                            continue  # File unchanged, skip

                        # Read and chunk file
                        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()

                        chunks = self._chunk_markdown(content, filepath)

                        # Embed and upsert chunks
                        for chunk in chunks:
                            embedding = self._get_embedding(chunk["text"])
                            self._upsert_chunk(collection_name, chunk, embedding)
                            stats["chunks_created"] += 1
                            stats["tokens_embedded"] += len(chunk["text"]) // 4

                        # Update manifest
                        self.manifest["files"][str(filepath)] = {
                            "hash": file_hash,
                            "last_indexed": datetime.now().isoformat(),
                            "chunks": len(chunks)
                        }

                        stats["files_processed"] += 1

                    except Exception as e:
                        stats["errors"].append(f"Error processing {filepath}: {str(e)}")

                stats["collections_processed"] += 1

            # Save manifest and log
            self._save_manifest()
            stats["duration_seconds"] = (datetime.now() - start_time).total_seconds()
            self._log_run(stats)

            # Print summary
            print(f"Embedding Pipeline Complete")
            print(f"  Collections: {stats['collections_processed']}")
            print(f"  Files indexed: {stats['files_processed']}")
            print(f"  Chunks created: {stats['chunks_created']}")
            print(f"  Tokens embedded: {stats['tokens_embedded']}")
            print(f"  Duration: {stats['duration_seconds']:.2f}s")
            if stats['errors']:
                print(f"  Errors: {len(stats['errors'])}")
                for err in stats['errors'][:5]:
                    print(f"    - {err}")

            return True

        except Exception as e:
            stats["errors"].append(f"Pipeline error: {str(e)}")
            stats["duration_seconds"] = (datetime.now() - start_time).total_seconds()
            self._log_run(stats)
            print(f"Pipeline failed: {e}")
            return False


if __name__ == "__main__":
    pipeline = EmbeddingPipeline()
    success = pipeline.run()
    sys.exit(0 if success else 1)
