#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Love 16 恋愛診断システム
MBTI形式の恋愛診断を実行し、結果を表示します。
"""

import json
import os
from typing import Dict, List, Tuple

class Love16Diagnosis:
    def __init__(self, data_file: str = "love16_data.json"):
        """診断システムを初期化"""
        self.data_file = data_file
        self.questions = []
        self.types = {}
        self.axis_weights = {}
        self.answers = {}
        self.load_data()
    
    def load_data(self):
        """JSONファイルから診断データを読み込み"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.questions = data['questions']
                self.types = data['types']
                self.axis_weights = data['axis_weights']
            print("✅ 診断データを読み込みました")
        except FileNotFoundError:
            print(f"❌ エラー: {self.data_file} が見つかりません")
            exit(1)
        except json.JSONDecodeError:
            print(f"❌ エラー: {self.data_file} の形式が正しくありません")
            exit(1)
    
    def display_question(self, question: Dict) -> str:
        """質問を表示し、回答を取得"""
        print(f"\n【問題 {question['id']}】")
        print(f"{question['text']}")
        print()
        
        for i, option in enumerate(question['options']):
            print(f"  {chr(65 + i)}. {option['label']}")
        
        while True:
            answer = input("\n回答を選択してください (A/B): ").upper().strip()
            if answer in ['A', 'B']:
                option_index = ord(answer) - ord('A')
                return question['options'][option_index]['value']
            else:
                print("❌ A または B を入力してください")
    
    def run_diagnosis(self):
        """診断を実行"""
        print("=" * 60)
        print("🌸 Love 16 恋愛診断 🌸")
        print("=" * 60)
        print("あなたの恋愛タイプを診断します。")
        print("26個の質問に答えてください。")
        print("=" * 60)
        
        # 各軸のスコアを初期化
        axis_scores = {
            'L': 0, 'F': 0,  # Lead/Follow
            'C': 0, 'A': 0,  # Cuddly/Accept
            'R': 0, 'P': 0,  # Realistic/Passionate
            'O': 0, 'E': 0   # Optimistic/Earnest
        }
        
        # 質問を順番に表示
        for question in self.questions:
            answer = self.display_question(question)
            self.answers[question['id']] = answer
            axis_scores[answer] += 1
        
        # 結果を判定
        result_type = self.determine_type(axis_scores)
        
        # 結果を表示
        self.display_result(result_type, axis_scores)
    
    def determine_type(self, axis_scores: Dict[str, int]) -> str:
        """軸のスコアから恋愛タイプを判定"""
        type_code = ""
        
        # Lead/Follow (7問)
        type_code += "L" if axis_scores['L'] >= 4 else "F"
        
        # Cuddly/Accept (5問)
        type_code += "C" if axis_scores['C'] >= 3 else "A"
        
        # Realistic/Passionate (7問)
        type_code += "R" if axis_scores['R'] >= 4 else "P"
        
        # Optimistic/Earnest (7問)
        type_code += "O" if axis_scores['O'] >= 4 else "E"
        
        return type_code
    
    def display_result(self, type_code: str, axis_scores: Dict[str, int]):
        """診断結果を表示"""
        print("\n" + "=" * 60)
        print("🎉 診断結果 🎉")
        print("=" * 60)
        
        if type_code in self.types:
            type_info = self.types[type_code]
            
            print(f"あなたの恋愛タイプは...")
            print(f"🌟 {type_info['name']} ({type_code}) 🌟")
            print()
            
            print("📝 基本性格:")
            print(f"   {type_info['description']}")
            print(f"   {type_info['personality']}")
            print()
            
            print("💕 恋愛性質:")
            print(f"   {type_info['love_style']}")
            print()
            
            print("💖 理想の恋愛・相手:")
            print(f"   {type_info['ideal']}")
            print()
            
            print("🤝 相性:")
            comp = type_info['compatibility']
            print(f"   💖 Best Type: {comp['best']}")
            print(f"   👍 Good Type: {', '.join(comp['good'])}")
            print(f"   🌀 Challenge Type: {comp['challenge']}")
            print()
        else:
            print(f"❌ エラー: タイプ {type_code} が見つかりません")
        
        # 軸別スコア詳細
        print("📊 軸別スコア詳細:")
        print(f"   Lead/Follow: L={axis_scores['L']}, F={axis_scores['F']} → {'Lead' if axis_scores['L'] >= 4 else 'Follow'}")
        print(f"   Cuddly/Accept: C={axis_scores['C']}, A={axis_scores['A']} → {'Cuddly' if axis_scores['C'] >= 3 else 'Accept'}")
        print(f"   Realistic/Passionate: R={axis_scores['R']}, P={axis_scores['P']} → {'Realistic' if axis_scores['R'] >= 4 else 'Passionate'}")
        print(f"   Optimistic/Earnest: O={axis_scores['O']}, E={axis_scores['E']} → {'Optimistic' if axis_scores['O'] >= 4 else 'Earnest'}")
        
        print("\n" + "=" * 60)
        print("診断ありがとうございました！ 💕")
        print("=" * 60)
    
    def save_result(self, type_code: str, axis_scores: Dict[str, int]):
        """結果をファイルに保存"""
        result_data = {
            "type": type_code,
            "type_name": self.types[type_code]['name'] if type_code in self.types else "Unknown",
            "axis_scores": axis_scores,
            "answers": self.answers
        }
        
        with open("diagnosis_result.json", 'w', encoding='utf-8') as f:
            json.dump(result_data, f, ensure_ascii=False, indent=2)
        
        print("📁 結果を diagnosis_result.json に保存しました")

def main():
    """メイン関数"""
    try:
        diagnosis = Love16Diagnosis()
        diagnosis.run_diagnosis()
        
        # 結果保存の確認
        save_result = input("\n結果をファイルに保存しますか？ (y/n): ").lower().strip()
        if save_result in ['y', 'yes', 'はい']:
            # 最後に判定されたタイプを取得するために再度計算
            axis_scores = {'L': 0, 'F': 0, 'C': 0, 'A': 0, 'R': 0, 'P': 0, 'O': 0, 'E': 0}
            for answer in diagnosis.answers.values():
                axis_scores[answer] += 1
            type_code = diagnosis.determine_type(axis_scores)
            diagnosis.save_result(type_code, axis_scores)
    
    except KeyboardInterrupt:
        print("\n\n👋 診断を中止しました")
    except Exception as e:
        print(f"\n❌ エラーが発生しました: {e}")

if __name__ == "__main__":
    main()