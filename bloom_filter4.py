#!/usr/bin/env python3
"""Bloom filter with optimal hash count and false positive estimation."""
import sys, math, hashlib

class BloomFilter:
    def __init__(self, capacity=1000, fp_rate=0.01):
        self.n = capacity; self.fp = fp_rate
        self.m = int(-capacity * math.log(fp_rate) / (math.log(2)**2))
        self.k = int((self.m / capacity) * math.log(2))
        self.bits = bytearray(self.m // 8 + 1); self.count = 0

    def _hashes(self, item):
        h1 = int(hashlib.md5(str(item).encode()).hexdigest(), 16)
        h2 = int(hashlib.sha1(str(item).encode()).hexdigest(), 16)
        return [(h1 + i * h2) % self.m for i in range(self.k)]

    def add(self, item):
        for h in self._hashes(item): self.bits[h // 8] |= (1 << (h % 8))
        self.count += 1

    def __contains__(self, item):
        return all(self.bits[h // 8] & (1 << (h % 8)) for h in self._hashes(item))

    def estimate_fp(self):
        return (1 - math.exp(-self.k * self.count / self.m)) ** self.k

    def info(self):
        set_bits = sum(bin(b).count("1") for b in self.bits)
        return f"Size: {self.m} bits ({self.m//8} bytes), {self.k} hashes, {self.count} items, fill: {set_bits/self.m:.1%}, est FP: {self.estimate_fp():.4%}"

def main():
    bf = BloomFilter(10000, 0.01)
    print("=== Bloom Filter ===")
    for i in range(5000): bf.add(f"item_{i}")
    print(bf.info())
    tp = sum(1 for i in range(5000) if f"item_{i}" in bf)
    fp = sum(1 for i in range(5000, 10000) if f"item_{i}" in bf)
    print(f"True positives: {tp}/5000, False positives: {fp}/5000 ({fp/5000:.2%})")

if __name__ == "__main__": main()
