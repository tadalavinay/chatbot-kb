import os
import glob
import asyncio
from typing import List, Dict, Tuple
import logging
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

class KnowledgeBaseManager:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        self.file_metadata = {}
        self.loaded = False
        
    async def load_knowledge_base(self, kb_path: str):
        """Load and index all .txt files from the knowledge base directory"""
        try:
            # Find all .txt files
            txt_files = glob.glob(os.path.join(kb_path, "**/*.txt"), recursive=True)
            logger.info(f"Found {len(txt_files)} .txt files")
            
            if not txt_files:
                logger.warning("No .txt files found in knowledge base")
                return
            
            # Read and process all documents
            all_chunks = []
            chunk_metadata = []
            
            for file_path in txt_files:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Split content into chunks
                    chunks = self._chunk_text(content, max_length=500)
                    
                    for i, chunk in enumerate(chunks):
                        all_chunks.append(chunk)
                        chunk_metadata.append({
                            'file_path': file_path,
                            'chunk_index': i,
                            'file_name': os.path.basename(file_path)
                        })
                        
                except Exception as e:
                    logger.error(f"Error reading file {file_path}: {str(e)}")
            
            if not all_chunks:
                logger.warning("No content found in knowledge base files")
                return
            
            # Create embeddings
            logger.info(f"Creating embeddings for {len(all_chunks)} chunks...")
            embeddings = self.model.encode(all_chunks, show_progress_bar=True)
            
            # Create FAISS index
            dimension = embeddings.shape[1]
            self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
            faiss.normalize_L2(embeddings)
            self.index.add(embeddings.astype('float32'))
            
            # Store documents and metadata
            self.documents = all_chunks
            self.file_metadata = chunk_metadata
            self.loaded = True
            
            logger.info(f"Knowledge base loaded with {len(all_chunks)} chunks from {len(txt_files)} files")
            
        except Exception as e:
            logger.error(f"Error loading knowledge base: {str(e)}")
            raise
    
    def _chunk_text(self, text: str, max_length: int = 500) -> List[str]:
        """Split text into chunks of approximately max_length characters"""
        chunks = []
        words = text.split()
        
        current_chunk = []
        current_length = 0
        
        for word in words:
            word_length = len(word) + 1  # +1 for space
            
            if current_length + word_length > max_length and current_chunk:
                chunks.append(' '.join(current_chunk))
                current_chunk = [word]
                current_length = word_length
            else:
                current_chunk.append(word)
                current_length += word_length
        
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks
    
    async def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """Search for relevant documents based on query"""
        if not self.loaded or self.index is None:
            return []
        
        # Create query embedding
        query_embedding = self.model.encode([query])
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = self.index.search(query_embedding.astype('float32'), top_k)
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.documents):
                results.append({
                    'content': self.documents[idx],
                    'metadata': self.file_metadata[idx],
                    'score': float(score)
                })
        
        return results
    
    def is_loaded(self) -> bool:
        """Check if knowledge base is loaded"""
        return self.loaded
    
    def get_files(self) -> List[str]:
        """Get list of loaded files"""
        if not self.loaded:
            return []
        
        files = set()
        for metadata in self.file_metadata:
            files.add(metadata['file_path'])
        
        return list(files)