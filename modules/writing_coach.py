"""
寫作教練核心模組
提供文法檢查、句子改進、詞彙建議
"""

import re
from typing import Dict, List
from modules.grammar_checker import GrammarChecker
from modules.vocabulary_analyzer import VocabularyAnalyzer

class WritingCoach:
    """
    英文寫作教練
    """
    
    def __init__(self):
        self.grammar_checker = GrammarChecker()
        self.vocabulary_analyzer = VocabularyAnalyzer()
    
    def analyze_writing(self, text: str) -> Dict:
        """
        分析寫作內容
        
        參數:
            text: 用戶輸入的英文文本
        
        返回:
            包含分析結果的字典
        """
        if not text or not text.strip():
            return {"error": "文本為空"}
        
        result = {
            "original_text": text,
            "grammar_errors": [],
            "improvements": [],
            "vocabulary": [],
            "score": 0
        }
        
        # 檢查文法
        result["grammar_errors"] = self.grammar_checker.check(text)
        
        # 提供改進建議
        result["improvements"] = self._get_improvements(text)
        
        # 提取詞彙
        result["vocabulary"] = self.vocabulary_analyzer.analyze(text)
        
        # 計算寫作評分
        result["score"] = self._calculate_score(result)
        
        return result
    
    def _get_improvements(self, text: str) -> List[Dict]:
        """
        提供句子改進建議
        """
        improvements = []
        
        # 簡單的句子改進建議示例
        suggestions = [
            {
                "pattern": r"\bvery\s+\w+",
                "original": "very",
                "suggestion": "使用更強有力的詞彙，例如 'extremely', 'incredibly', 'remarkably'"
            },
            {
                "pattern": r"\bthere is\b",
                "original": "there is",
                "suggestion": "考慮使用更具體的動詞來改進句子結構"
            },
            {
                "pattern": r"\bI think\b",
                "original": "I think",
                "suggestion": "使用 'In my opinion', 'I believe', 'It seems' 等表達方式"
            }
        ]
        
        for suggestion in suggestions:
            if re.search(suggestion["pattern"], text, re.IGNORECASE):
                match = re.search(suggestion["pattern"], text, re.IGNORECASE)
                improvements.append({
                    "original": match.group(0),
                    "suggestion": suggestion["suggestion"]
                })
        
        return improvements[:3]  # 最多返回3個建議
    
    def _calculate_score(self, result: Dict) -> float:
        """
        根據分析結果計算寫作評分 (0-10)
        """
        score = 10.0
        
        # 扣除文法錯誤分數
        score -= len(result["grammar_errors"]) * 1.5
        
        # 扣除改進空間分數
        score -= len(result["improvements"]) * 0.5
        
        # 獎勵詞彙多樣性
        if len(result["vocabulary"]) > 5:
            score += 1
        
        # 確保分數在 0-10 之間
        return max(0, min(10, score))
