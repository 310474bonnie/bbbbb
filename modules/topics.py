"""
台灣學測英文作文題目庫
參考大考中心歷屆試題及最新考題
"""

ESSAY_TOPICS = [
    {
        "title": "🌪️ 2025學測真題：颱風假 (Typhoon Holidays)",
        "description": "根據圖片情境，描述颱風假期間的不同現象，並發表你的看法",
        "prompt": """Directions: Write an essay based on the following scenario.

Typhoon holidays are a common occurrence in Taiwan. When a typhoon is announced, many people take time off work or school. Some people use this time to relax and have fun, while others use it to prepare and stay safe. Some even venture out despite the danger.

Please write about:
1. Different ways people spend their typhoon holiday
2. Your opinion on whether typhoon holidays are beneficial
3. What you usually do during a typhoon holiday

Your essay should be approximately 200-300 words.""",
        "keywords": ["typhoon", "holiday", "safety", "prepare", "relax"],
        "difficulty": "high",
        "year": 2025
    },
    {
        "title": "📚 2024學測題目：日常生活素養",
        "description": "根據生活情景描述你的經驗和想法，展示批判思維",
        "prompt": """Directions: Choose one of the following topics and write an essay.

Topic 1 - Social Media Usage:
Many teenagers spend hours on social media every day. What are the positive and negative effects? How does it influence your life?

Topic 2 - Environmental Protection:
Climate change is a serious global issue. What steps can individuals take to help protect the environment?

Your essay should be approximately 200-250 words.""",
        "keywords": ["social media", "environment", "lifestyle", "impact"],
        "difficulty": "high",
        "year": 2024
    },
    {
        "title": "🎓 經典學測題：教育價值觀",
        "description": "討論教育的目的和重要性，表達你的觀點",
        "prompt": """What is the purpose of education? 

Many people believe education is only about getting good grades and passing exams. However, others think education should focus on developing life skills and character. 

Write an essay discussing:
1. What you think the purpose of education should be
2. Why both academic knowledge and life skills are important
3. How schools can better prepare students for the future

Your essay should be approximately 200-250 words.""",
        "keywords": ["education", "skills", "knowledge", "character", "future"],
        "difficulty": "medium-high",
        "year": "classic"
    },
    {
        "title": "💼 應考題型：職業選擇與人生規劃",
        "description": "描述你的職業夢想和達成計畫",
        "prompt": """Directions: Write about your future career plans.

Many high school students struggle with choosing a career path. Some know exactly what they want to do, while others are still exploring their options.

Please write about:
1. What career you are interested in and why
2. What skills and qualifications are needed for this career
3. What steps you will take to achieve this goal

Your essay should be approximately 200-300 words.""",
        "keywords": ["career", "skills", "goal", "future", "passion"],
        "difficulty": "medium",
        "year": "common"
    },
    {
        "title": "🌍 時事議題：科技與社會",
        "description": "分析科技對現代社會的正負面影響",
        "prompt": """How has technology changed our society?

Technology is advancing at an incredible pace. While it brings many benefits, it also creates new challenges. From social media to artificial intelligence, technology influences every aspect of our lives.

Write an essay discussing:
1. Positive impacts of technology on modern society
2. Negative impacts or concerns about technology
3. How we should balance technology use in our daily lives

Your essay should be approximately 200-250 words.""",
        "keywords": ["technology", "society", "artificial intelligence", "digital", "innovation"],
        "difficulty": "high",
        "year": "common"
    },
    {
        "title": "👥 學測常考：人際關係與溝通",
        "description": "探討友誼、家庭或人與人之間的溝通",
        "prompt": """What makes a good friend?

Friendship is an important part of our lives. Good friends support us, listen to us, and help us through difficult times. However, maintaining friendships requires effort and understanding.

Please write about:
1. Qualities you think a good friend should have
2. How to maintain a good friendship
3. An example of a meaningful friendship in your life

Your essay should be approximately 180-250 words.""",
        "keywords": ["friendship", "communication", "trust", "support", "relationship"],
        "difficulty": "medium",
        "year": "common"
    }
]

# 學測評分標準
GRADING_CRITERIA = {
    "content": {
        "weight": 0.40,
        "description": "內容完整性、相關性、深度、邏輯性"
    },
    "organization": {
        "weight": 0.20,
        "description": "段落組織、承轉合、結構清晰度"
    },
    "grammar": {
        "weight": 0.20,
        "description": "文法正確性、句型多樣性"
    },
    "vocabulary": {
        "weight": 0.15,
        "description": "詞彙精確性、用詞適當性、詞彙難度"
    },
    "mechanics": {
        "weight": 0.05,
        "description": "拼寫、標點、大寫"
    }
}

# 學測作文等級標準（0-15分）
PERFORMANCE_LEVELS = {
    "excellent": {
        "score_range": (13, 15),
        "description": "優秀：內容充實、組織完善、文法幾乎無誤、用詞精當",
        "emoji": "⭐⭐⭐"
    },
    "good": {
        "score_range": (10, 12),
        "description": "良好：內容充分、組織清楚、文法大致正確、用詞適當",
        "emoji": "⭐⭐"
    },
    "average": {
        "score_range": (7, 9),
        "description": "中等：內容尚可、組織可以、文法有些許錯誤、用詞尚稱適當",
        "emoji": "⭐"
    },
    "below_average": {
        "score_range": (4, 6),
        "description": "待改進：內容略顯不足、組織欠佳、文法錯誤較多、用詞不當",
        "emoji": ""
    },
    "poor": {
        "score_range": (0, 3),
        "description": "需加強：內容不足、組織混亂、文法錯誤多、用詞不適當",
        "emoji": ""
    }
}
