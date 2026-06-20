"""
詞彙分析模組
提取和分析文本中的詞彙
"""

import re
from typing import List, Dict

class VocabularyAnalyzer:
    """
    詞彙分析器
    """
    
    def __init__(self):
        self.vocabulary_db = self._init_vocabulary_db()
    
    def _init_vocabulary_db(self) -> Dict[str, dict]:
        """
        初始化詞彙數據庫
        """
        return {
            "pursue": {"pos": "動詞", "definition": "追求、從事", "example": "pursue a career"},
            "remarkable": {"pos": "形容詞", "definition": "值得注意的、非凡的", "example": "a remarkable achievement"},
            "unforgettable": {"pos": "形容詞", "definition": "難忘的", "example": "an unforgettable experience"},
            "significant": {"pos": "形容詞", "definition": "重要的、有意義的", "example": "a significant impact"},
            "transform": {"pos": "動詞", "definition": "轉變、改變", "example": "transform society"},
            "sustainable": {"pos": "形容詞", "definition": "可持續的", "example": "sustainable development"},
            "innovative": {"pos": "形容詞", "definition": "創新的", "example": "innovative ideas"},
            "consequently": {"pos": "副詞", "definition": "因此、所以", "example": "consequently, we must act"},
            "facilitate": {"pos": "動詞", "definition": "促進、簡化", "example": "facilitate communication"},
            "profound": {"pos": "形容詞", "definition": "深刻的、深遠的", "example": "a profound impact"},
        }
    
    def analyze(self, text: str) -> List[Dict]:
        """
        分析文本中的詞彙
        
        參數:
            text: 要分析的文本
        
        返回:
            文本中找到的高級詞彙列表
        """
        words = re.findall(r"\b\w+\b", text.lower())
        found_vocabulary = []
        
        for word in set(words):
            if word in self.vocabulary_db:
                vocab_info = self.vocabulary_db[word]
                found_vocabulary.append({
                    "word": word,
                    "pos": vocab_info["pos"],
                    "definition": vocab_info["definition"],
                    "example": vocab_info["example"]
                })
        
        return found_vocabulary[:5]  # 最多返回5個詞彙
