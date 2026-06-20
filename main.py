#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
English Writing Coach - 英文寫作教師
幫助學習者改進英文寫作、文法、詞彙
"""

import sys
from modules.writing_coach import WritingCoach
from modules.topics import ESSAY_TOPICS

def main():
    """
    主程式入口
    """
    print("\n" + "="*60)
    print("  歡迎使用 English Writing Coach - 英文寫作教師")
    print("="*60)
    print("\n幫助你：✍️ 改進寫作 | ✅ 修正文法 | 💡 優化表達 | 📚 擴展詞彙")
    print("\n")
    
    # 顯示可用題目
    print("📚 可用的寫作題目：\n")
    for idx, topic in enumerate(ESSAY_TOPICS, 1):
        print(f"{idx}. {topic['title']}")
        print(f"   → {topic['description']}\n")
    
    # 選擇題目
    while True:
        try:
            choice = int(input("請選擇題目編號 (1-5): "))
            if 1 <= choice <= len(ESSAY_TOPICS):
                selected_topic = ESSAY_TOPICS[choice - 1]
                break
            else:
                print("❌ 請輸入 1-5 之間的數字")
        except ValueError:
            print("❌ 請輸入有效的數字")
    
    # 初始化寫作教練
    coach = WritingCoach()
    
    print(f"\n✨ 你選擇了: {selected_topic['title']}")
    print(f"📝 題目: {selected_topic['prompt']}")
    print("\n按 Ctrl+C 可以隨時退出。開始寫作吧！\n")
    print("="*60 + "\n")
    
    # 寫作練習
    paragraph_count = 0
    try:
        while True:
            paragraph_count += 1
            print(f"📄 第 {paragraph_count} 段：")
            user_text = input("你的英文: ").strip()
            
            if not user_text:
                print("⚠️ 請輸入一些文字\n")
                paragraph_count -= 1
                continue
            
            print("\n🔍 分析中...\n")
            
            # 分析用戶輸入
            result = coach.analyze_writing(user_text)
            
            # 顯示反饋
            display_feedback(result)
            
            # 詢問是否繼續
            print("\n你想要：")
            print("1. 繼續寫下一段")
            print("2. 重新寫這一段")
            print("3. 完成寫作")
            
            choice = input("\n請選擇 (1-3): ").strip()
            
            if choice == "2":
                paragraph_count -= 1
                print("")
            elif choice == "3":
                break
            elif choice != "1":
                print("❌ 無效選擇，繼續寫下一段\n")
            else:
                print("")
    
    except KeyboardInterrupt:
        print("\n\n👋 再見！")
        sys.exit(0)
    
    # 顯示最終統計
    print("\n" + "="*60)
    print(f"📊 完成統計：共寫了 {paragraph_count} 段")
    print("="*60)
    print("\n感謝使用 English Writing Coach！繼續加油！🚀\n")

def display_feedback(result):
    """
    顯示分析反饋
    """
    # 文法錯誤
    if result.get('grammar_errors'):
        print("❌ 文法錯誤：")
        for error in result['grammar_errors']:
            print(f"   • {error}")
    else:
        print("✅ 文法檢查：沒有發現明顯錯誤")
    
    print()
    
    # 改進建議
    if result.get('improvements'):
        print("💡 改進建議：")
        for improvement in result['improvements']:
            print(f"   • 原句: {improvement['original']}")
            print(f"     建議: {improvement['suggestion']}")
    
    print()
    
    # 詞彙學習
    if result.get('vocabulary'):
        print("📚 詞彙學習：")
        for word in result['vocabulary']:
            print(f"   • {word['word']} ({word['pos']}) = {word['definition']}")
    
    print()
    
    # 寫作評分
    if result.get('score'):
        print(f"⭐ 寫作品質評分: {result['score']}/10")

if __name__ == "__main__":
    main()