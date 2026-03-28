#!/usr/bin/env python3
"""Bloom filter — probabilistic set membership with FP rate control."""
import sys, math, hashlib
class BloomFilter:
    def __init__(self, n, fp_rate=0.01):
        self.size = int(-n * math.log(fp_rate) / (math.log(2)**2))
        self.k = int(self.size / n * math.log(2))
        self.bits = bytearray(self.size // 8 + 1); self.count = 0
    def _hashes(self, item):
        for i in range(self.k):
            h = int(hashlib.sha256(f"{item}:{i}".encode()).hexdigest(), 16)
            yield h % self.size
    def add(self, item):
        for h in self._hashes(item): self.bits[h//8] |= 1 << (h%8)
        self.count += 1
    def __contains__(self, item):
        return all(self.bits[h//8] & (1 << (h%8)) for h in self._hashes(item))
def cli():
    n = int(sys.argv[1]) if len(sys.argv)>1 else 1000
    bf = BloomFilter(n, 0.01)
    for i in range(n): bf.add(f"item-{i}")
    fp = sum(1 for i in range(n, n*2) if f"item-{i}" in bf)
    print(f"  Size: {bf.size} bits ({bf.size//8} bytes), {bf.k} hashes")
    print(f"  Items: {bf.count}, FP rate: {fp/n*100:.2f}%")
if __name__ == "__main__": cli()
