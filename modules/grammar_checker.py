"""
文法檢查模組
"""

import re
from typing import List

class GrammarChecker:
    """
    文法檢查器
    """
    
    def __init__(self):
        self.common_errors = self._init_common_errors()
    
    def _init_common_errors(self) -> List[dict]:
        """
        初始化常見文法錯誤規則
        """
        return [
            {
                "pattern": r"\ba\s+[aeiou]",
                "message": "應該使用 'an' 而不是 'a' (在元音前使用 'an')",
                "type": "Article"
            },
            {
                "pattern": r"\ba\s+[^aeiou]\w*\s+(is|are)",
                "message": "檢查冠詞和動詞的搭配",
                "type": "Subject-Verb Agreement"
            },
            {
                "pattern": r"\b(their|its)\s+(are|is)\b",
                "message": "代詞和動詞搭配可能有誤",
                "type": "Pronoun-Verb Agreement"
            },
            {
                "pattern": r"\b(know|goes|have|has)\s+to\s+\w+ing",
                "message": "動詞形式可能有誤。檢查動詞後是否應該使用不定詞或進行式",
                "type": "Verb Form"
            },
            {
                "pattern": r"\bwould\s+of\b",
                "message": "應該是 'would have' 而不是 'would of'",
                "type": "Common Mistake"
            },
            {
                "pattern": r"\b(its|it's)\s+[^aeiou']",
                "message": "確認是否正確使用了 'its' (所有格) 或 'it's' (it is)",
                "type": "Possessive vs Contraction"
            },
            {
                "pattern": r"\b(your|you're)\s+",
                "message": "確認是否正確使用了 'your' (所有格) 或 'you're' (you are)",
                "type": "Possessive vs Contraction"
            }
        ]
    
    def check(self, text: str) -> List[str]:
        """
        檢查文本中的文法錯誤
        
        參數:
            text: 要檢查的文本
        
        返回:
            發現的文法錯誤列表
        """
        errors = []
        
        for rule in self.common_errors:
            if re.search(rule["pattern"], text, re.IGNORECASE):
                match = re.search(rule["pattern"], text, re.IGNORECASE)
                if match:
                    error_msg = f"【{rule['type']}】: {rule['message']}"
                    if error_msg not in errors:
                        errors.append(error_msg)
        
        return errors
