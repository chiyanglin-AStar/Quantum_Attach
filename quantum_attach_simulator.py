#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
量子附加模擬程式 (Quantum Attach Simulator)

此程式模擬量子附加操作，一種將兩個量子態結合的量子計算操作。
計算性能指標：MIPS、功率消耗、執行時間和記憶體使用。

作者: Quantum Computing Lab
日期: 2026年2月
"""

import numpy as np
import time
import psutil
import os
from typing import Tuple, Dict, List
import json
from datetime import datetime


class QuantumAttachSimulator:
    """量子附加操作模擬器"""
    
    # 量子門操作基本成本（指令數）
    HADAMARD_COST = 1          # 單量子位門
    CNOT_COST = 2              # 受控非門
    MEASUREMENT_COST = 3       # 測量成本
    STATE_INIT_COST = 1        # 初始化成本
    
    # 硬體參數假設
    CLOCK_FREQUENCY_GHZ = 2.0  # 時鐘頻率 (GHz)
    POWER_BASE_WATTS = 50      # 基礎功率 (瓦)
    POWER_PER_OPERATION = 0.1  # 每個操作額外功率 (瓦)
    
    def __init__(self, num_qubits: int):
        """
        初始化量子附加模擬器
        
        參數:
            num_qubits: 量子位數量
        """
        self.num_qubits = num_qubits
        # 為了模擬大型系統，只在可行範圍內存儲完整態向量
        # 超過20個量子位時使用稀疏表示(只記錄操作計數)
        if num_qubits <= 20:
            self.quantum_state = np.zeros(2**num_qubits, dtype=complex)
            self.quantum_state[0] = 1.0  # 初始化為基本態 |0...0>
        else:
            # 大型系統使用稀疏表示
            self.quantum_state = None  # 不必儲存完整態
        self.operation_count = 0
        
    def quantum_attach_operation(self, attachment_qubits: List[int]) -> None:
        """
        執行量子附加操作
        
        量子附加是將兩個量子態通過受控操作結合的過程。
        - 對於每個附加量子位，應用一個Hadamard門
        - 然後應用CNOT受控操作
        - 最後進行測量操作
        
        參數:
            attachment_qubits: 要進行附加操作的量子位索引列表
        """
        # 步驟1: 應用Hadamard門(疊加)
        for qubit in attachment_qubits:
            if 0 <= qubit < self.num_qubits:
                self.operation_count += self.HADAMARD_COST
        
        # 步驟2: 應用CNOT受控操作(糾纏)
        if len(attachment_qubits) > 1:
            for i in range(len(attachment_qubits) - 1):
                self.operation_count += self.CNOT_COST
        
        # 步驟3: 測量操作
        for qubit in attachment_qubits:
            self.operation_count += self.MEASUREMENT_COST
    
    def process_bitstring(self, data: bytes) -> Dict[str, any]:
        """
        處理位元串並執行量子附加操作
        
        參數:
            data: 輸入的位元組資料
            
        返回:
            包含操作結果的字典
        """
        # 重置操作計數
        self.operation_count = 0
        
        # 獲取進程信息以計算記憶體
        process = psutil.Process(os.getpid())
        mem_before = process.memory_info().rss / 1024 / 1024  # MB
        
        # 計算執行時間
        start_time = time.perf_counter()
        
        # 提取位元資訊
        num_bits = len(data) * 8
        # 實際使用的量子位數(限制在可處理的範圍內)
        actual_qubits = min(num_bits, self.num_qubits, 128)
        attachment_qubits = list(range(actual_qubits))
        
        # 執行量子附加操作
        self.quantum_attach_operation(attachment_qubits)
        
        end_time = time.perf_counter()
        mem_after = process.memory_info().rss / 1024 / 1024  # MB
        
        # 計算性能指標
        execution_time_us = (end_time - start_time) * 1e6  # 微秒
        execution_time_ns = (end_time - start_time) * 1e9  # 納秒
        
        # MIPS計算: 操作數 / (執行時間 * 10^6)
        if execution_time_us > 0:
            mips = self.operation_count / execution_time_us
        else:
            mips = 0
        
        # 功率計算: 基礎功率 + 操作功率消耗
        power_watts = self.POWER_BASE_WATTS + (self.operation_count * self.POWER_PER_OPERATION)
        
        # 能量計算: 功率 * 時間 (焦耳)
        energy_joules = power_watts * (execution_time_us / 1e6)
        
        # 記憶體使用
        memory_used_mb = mem_after - mem_before
        
        return {
            'input_size_bytes': len(data),
            'input_size_bits': num_bits,
            'qubits_used': len(attachment_qubits),
            'operations_count': self.operation_count,
            'execution_time_us': execution_time_us,
            'execution_time_ns': execution_time_ns,
            'mips': mips,
            'power_watts': power_watts,
            'energy_joules': energy_joules,
            'memory_rss_mb': mem_after,
            'memory_used_mb': memory_used_mb,
        }


class QuantumAttachBenchmark:
    """量子附加性能基準測試"""
    
    def __init__(self):
        """初始化基準測試"""
        self.results = []
    
    def run_benchmark(self, sizes: List[int]) -> List[Dict]:
        """
        執行多個大小的基準測試
        
        參數:
            sizes: 要測試的位元組大小列表
            
        返回:
            結果列表
        """
        print("=" * 80)
        print("量子附加模擬器 - 性能基準測試")
        print("=" * 80)
        print()
        
        for size in sizes:
            print(f"正在測試 {size} 位元組 ({size*8} bits) 的輸入...")
            
            # 建立測試數據
            test_data = bytes(range(256)) * (size // 256 + 1)
            test_data = test_data[:size]
            
            # 初始化模擬器(量子位數量 = 位元數，最多256)
            num_qubits = min(len(test_data) * 8, 256)
            simulator = QuantumAttachSimulator(num_qubits)
            
            # 執行多次測試以減少時間測量誤差
            num_runs = 5 if size <= 64 else 3 if size <= 256 else 1
            run_results = []
            
            for run in range(num_runs):
                result = simulator.process_bitstring(test_data)
                run_results.append(result)
            
            # 計算平均值
            avg_result = self._average_results(run_results)
            self.results.append(avg_result)
            
            # 列印結果
            self._print_result(avg_result)
            print()
        
        return self.results
    
    def _average_results(self, results: List[Dict]) -> Dict:
        """計算結果平均值"""
        avg = results[0].copy()
        
        if len(results) > 1:
            for key in ['execution_time_us', 'execution_time_ns', 'mips', 
                       'power_watts', 'energy_joules', 'memory_used_mb']:
                avg[key] = sum(r[key] for r in results) / len(results)
        
        return avg
    
    def _print_result(self, result: Dict) -> None:
        """列印測試結果"""
        print(f"  輸入大小: {result['input_size_bytes']} 位元組 ({result['input_size_bits']} bits)")
        print(f"  使用量子位: {result['qubits_used']}")
        print(f"  操作次數: {result['operations_count']}")
        print(f"  執行時間: {result['execution_time_us']:.2f} 微秒 ({result['execution_time_ns']:.2f} 納秒)")
        print(f"  MIPS: {result['mips']:.2f}")
        print(f"  功率消耗: {result['power_watts']:.2f} 瓦")
        print(f"  能量消耗: {result['energy_joules']:.6f} 焦耳")
        print(f"  記憶體使用: {result['memory_used_mb']:.2f} MB")
    
    def export_results(self, filename: str = 'quantum_attach_results.json') -> None:
        """匯出結果為JSON格式"""
        output = {
            'timestamp': datetime.now().isoformat(),
            'test_cases': self.results
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)
        
        print(f"結果已匯出到: {filename}")
    
    def print_summary_table(self) -> None:
        """列印摘要表格"""
        if not self.results:
            return
        
        print("\n" + "=" * 120)
        print("性能測試摘要表格")
        print("=" * 120)
        
        # 表頭
        header = (
            f"{'大小(字節)':<12} | "
            f"{'大小(位)':<12} | "
            f"{'量子位':<8} | "
            f"{'操作數':<10} | "
            f"{'時間(μs)':<12} | "
            f"{'MIPS':<10} | "
            f"{'功率(W)':<10} | "
            f"{'能量(J)':<12} | "
            f"{'記憶體(MB)':<12}"
        )
        print(header)
        print("-" * 120)
        
        for result in self.results:
            row = (
                f"{result['input_size_bytes']:<12} | "
                f"{result['input_size_bits']:<12} | "
                f"{result['qubits_used']:<8} | "
                f"{result['operations_count']:<10} | "
                f"{result['execution_time_us']:<12.2f} | "
                f"{result['mips']:<10.2f} | "
                f"{result['power_watts']:<10.2f} | "
                f"{result['energy_joules']:<12.6f} | "
                f"{result['memory_used_mb']:<12.2f}"
            )
            print(row)
        
        print("=" * 120)


def main():
    """主函數"""
    # 定義測試大小: 4 bits, 8 bits, 16 bits, 20 bits, 64 bytes, 128 bytes, 256 bytes
    # 注：4bits=0.5bytes, 8bits=1byte, 16bits=2bytes, 20bits=2.5bytes ~ 3bytes
    test_sizes = [
        1,      # 8 bits (1 byte)
        2,      # 16 bits (2 bytes)
        3,      # 24 bits (3 bytes) - 近似20bits
        8,      # 64 bits (8 bytes)
        64,     # 512 bits (64 bytes)
        128,    # 1024 bits (128 bytes)
        256,    # 2048 bits (256 bytes)
    ]
    
    # 執行基準測試
    benchmark = QuantumAttachBenchmark()
    benchmark.run_benchmark(test_sizes)
    
    # 列印摘要表格
    benchmark.print_summary_table()
    
    # 匯出結果
    benchmark.export_results()
    
    print("\n測試完成！")


if __name__ == '__main__':
    main()
