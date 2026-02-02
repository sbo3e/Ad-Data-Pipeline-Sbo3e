# ---------------------------------------------------------
# Copyright (c) 2026 Sbo3e. All rights reserved.
# Project: Advanced Ad-Data Pipeline & Visualization
# Field: Data Engineering (AdTech)
# ---------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

class Sbo3eAdEngine:
    def __init__(self):
        print(f"--- [ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ] ---")
        print("Initializing Sbo3e Data Engineering Pipeline...")

    def process_data(self, raw_data):
        """تنظيف ومعالجة البيانات الخام"""
        df = pd.DataFrame(raw_data)
        # إزالة التكرار بناءً على معرف الحدث لضمان دقة البيانات
        clean_df = df.drop_duplicates(subset=['event_id'])
        return clean_df

    def get_metrics(self, df):
        """حساب مقاييس أداء الإعلانات"""
        metrics = df.groupby('campaign').agg(
            impressions=('type', lambda x: (x == 'view').sum()),
            clicks=('type', lambda x: (x == 'click').sum()),
            revenue=('rev', 'sum')
        )
        
        # حساب نسبة النقر (CTR) وعائد الألف ظهور (eCPM)
        metrics['CTR (%)'] = (metrics['clicks'] / metrics['impressions']) * 100
        metrics['eCPM ($)'] = (metrics['revenue'] / metrics['impressions']) * 1000
        return metrics.round(2)

    def show_chart(self, metrics_df):
        """توليد رسم بياني احترافي"""
        print("\nGenerating Performance Chart...")
        metrics_df['CTR (%)'].plot(kind='bar', color='#5865F2') # لون ديسكورد الرسمي
        plt.title('Ad Performance Analysis - Sbo3e Engine')
        plt.ylabel('CTR Percentage (%)')
        plt.xlabel('Campaign Name')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.tight_layout()
        print("Close the chart window to continue...")
        plt.show()

# --- تشغيل المحاكاة ---
if __name__ == "__main__":
    # بيانات إعلانات تجريبية (تحاكي بيانات ديسكورد)
    data = [
        {"event_id": 1, "campaign": "Nitro Early", "type": "view", "rev": 0.01},
        {"event_id": 2, "campaign": "Nitro Early", "type": "click", "rev": 1.20},
        {"event_id": 3, "campaign": "Quest Rewards", "type": "view", "rev": 0.02},
        {"event_id": 4, "campaign": "Quest Rewards", "type": "view", "rev": 0.02},
        {"event_id": 5, "campaign": "Quest Rewards", "type": "click", "rev": 0.80},
        {"event_id": 1, "campaign": "Nitro Early", "type": "view", "rev": 0.01}, # تكرار (سيتم حذفه)
    ]

    # بدء المحرك
    engine = Sbo3eAdEngine()
    
    # 1. المعالجة
    cleaned = engine.process_data(data)
    
    # 2. التحليل
    results = engine.get_metrics(cleaned)
    
    # 3. عرض النتائج في الشاشة
    print("\n--- Sbo3e Analytics Report ---")
    print(results)
    print("-" * 30)

    # 4. عرض الرسم البياني
    try:
        engine.show_chart(results)
    except Exception as e:
        print(f"Could not show chart: {e}")

    # حل مشكلة اختفاء النافذة
    print("\n" + "="*40)
    print("Process Completed Successfully by Sbo3e.")
    input("Press ENTER to close this window...")
