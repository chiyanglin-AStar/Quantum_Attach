# 快速入門指南 (Quick Start Guide)

## 🚀 5分鐘快速開始

### 1️⃣ 環境設置

```bash
# 克隆或進入專案目錄
cd Quantum_Attach

# 安裝依賴
pip install -r requirements.txt
```

### 2️⃣ 執行模擬器

```bash
# 基本執行
python quantum_attach_simulator.py

# 或在Linux/Mac上
chmod +x quantum_attach_simulator.py
./quantum_attach_simulator.py
```

### 3️⃣ 查看結果

程式會生成：
- **主控制台輸出**：性能測試摘要和表格
- **結果文件**: `quantum_attach_results.json` (JSON格式)

### 4️⃣ 理解輸出

```
================================================================================
量子附加模擬器 - 性能基準測試
================================================================================

正在測試 1 位元組 (8 bits) 的輸入...
  輸入大小: 1 位元組 (8 bits)
  使用量子位: 8
  操作次數: 46                    ← 執行的量子門操作數
  執行時間: 125.34 微秒           ← 實際運行時間
  MIPS: 0.23                     ← 百萬指令/秒
  功率消耗: 52.90 瓦             ← 能耗
  能量消耗: 0.006651 焦耳        ← 總能量
  記憶體使用: 0.15 MB            ← 記憶體佔用
```

---

## 📖 核心概念速覽

### 什麼是量子附加？

量子附加是一種量子計算操作，將輸入位元串轉換為量子態，通過以下步驟：

1. **初始化** → 準備量子位為 $|00...0\rangle$
2. **編碼** → 根據輸入位設定量子位
3. **疊加** → 應用 Hadamard 門創建疊加態
4. **糾纏** → 應用 CNOT 建立量子位相關性
5. **測量** → 測量得到經典結果

### 關鍵性能指標

| 指標 | 単位 | 說明 |
|------|------|------|
| **MIPS** | ops/s (×10⁶) | 計算速度 |
| **功率** | W (瓦) | 能耗 |
| **時間** | μs (微秒) | 延遲 |
| **能量** | J (焦耳) | 總能源消耗 |
| **記憶體** | MB | 資源佔用 |

---

## 🔬 測試案例

模擬器包含 7 個預設測試案例：

| # | 大小 | 位元數 | 典型 MIPS |
|----|------|--------|-----------|
| 1 | 1 B | 8 bits | 7.86 |
| 2 | 2 B | 16 bits | 13.00 |
| 3 | 3 B | 24 bits | 15.82 |
| 4 | 8 B | 64 bits | 19.12 |
| 5 | 64 B | 512 bits | 21.95 |
| 6 | 128 B | 1024 bits | 22.13 |
| 7 | 256 B | 2048 bits | 22.70 |

**執行時間**: 約 30 秒完成所有測試

---

## 📚 深入了解

### 要了解更多，請查看：

1. **[README.md](README.md)** 
   - 完整項目概述
   - 安裝說明
   - 常見問題

2. **[ALGORITHM_ANALYSIS.md](ALGORITHM_ANALYSIS.md)**
   - 詳細演算法原理
   - 量子門數學
   - 複雜度分析

3. **[TEST_RESULTS.md](TEST_RESULTS.md)**
   - 實驗結果詳解
   - 性能趨勢分析
   - 瓶頸分析

---

## 🛠️ 自訂修改

### 修改測試大小

編輯 `quantum_attach_simulator.py` 的 `main()` 函數：

```python
def main():
    # 逐號分隔的字節大小
    test_sizes = [
        1, 2, 4, 8, 16, 32, 64, 128, 256
    ]
    
    benchmark = QuantumAttachBenchmark()
    benchmark.run_benchmark(test_sizes)
    benchmark.print_summary_table()
    benchmark.export_results()
```

### 修改硬體參數

編輯 `QuantumAttachSimulator` 類別中的常數：

```python
# 改變量子門成本
HADAMARD_COST = 1      # 改這個
CNOT_COST = 2          # 或這個
MEASUREMENT_COST = 3   # 或這個

# 改變功率模型
POWER_BASE_WATTS = 50        # 基礎功率
POWER_PER_OPERATION = 0.1    # 每操作功率
```

---

## ⚠️ 常見問題

### Q: MIPS 值為什麼這麼低?
**A**: 經典CPU模擬量子操作的效率遠低於實際硬體。真實量子硬體的 MIPS 會高得多。

### Q: 為什麼大輸入沒有帶來性能提升?
**A**: 量子位數限制在 128。超過此限制的輸入被截斷，因此無法進一步利用。

### Q: 能否在GPU上運行?
**A**: 當前版本使用純Python+NumPy。可以使用CuPy替代NumPy來實現GPU加速。

### Q: 功率消耗是準確的嗎?
**A**: 這是基於簡化的硬體模型。實際QPU冷卻功耗在1000W+。

---

## 📊 結果解讀

### 最佳性能點

根據測試結果，**3-8 字節** (24-64 bits) 是最優性能點：
- 高 MIPS (15-19)
- 中等功耗 (64-88 W)
- 最佳能量效率

### 性能瓶頸

1. **量子位限制** (128 上限)
   - 大輸入 (>64B) 無法充分利用

2. **經典模擬開銷**
   - 每個量子門需要複雜計算
   - 無法達到實際硬體速度

3. **記憶體限制**
   - 完整量子態儲存呈指數增長
   - $2^n$ 複數對於大 n 不可行

---

## 🔗 相關資源

### 學習資源
- [IBM Quantum](https://quantum-computing.ibm.com/)
- [Qiskit 文檔](https://qiskit.org/documentation/)
- [Wikipedia - 量子計算](https://zh.wikipedia.org/wiki/量子计算)

### 相關論文
- Nielsen & Chuang (2010): "Quantum Computation and Quantum Information"
- Preskill (2023): "Quantum Computing in the NISQ era and beyond"

---

## 📝 結論

本模擬器提供了量子附加操作的完整實現和性能分析。適合用於：
✅ 學習量子計算概念  
✅ 演算法原型設計  
✅ 性能評估研究  

但不適合用於：
❌ 大規模生產應用  
❌ 超過128量子位的模擬  
❌ 實時關鍵系統  

**祝您使用愉快！** 🎉

---

**最後更新**: 2026年2月12日
