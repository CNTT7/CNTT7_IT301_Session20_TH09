"""So sanh danh sach chia khoi tu cai dat don gian voi list.insort."""
from bisect import insort
import random
import time


class BlockSortedList:
    """Danh sach chia khoi, moi khoi duoc giu theo thu tu."""

    def __init__(self, block_size=256):
        self.block_size = block_size
        self.blocks = []

    def add(self, value):
        if not self.blocks:
            self.blocks.append([value])
            return
        block_index = 0
        while block_index < len(self.blocks) - 1 and value >= self.blocks[block_index][-1]:
            block_index += 1
        insort(self.blocks[block_index], value)
        if len(self.blocks[block_index]) > 2 * self.block_size:
            middle = len(self.blocks[block_index]) // 2
            left = self.blocks[block_index][:middle]
            right = self.blocks[block_index][middle:]
            self.blocks[block_index:block_index + 1] = [left, right]


if __name__ == "__main__":
    rng = random.Random(2027)
    values = [rng.randint(0, 1000000) for _ in range(50000)]

    insort_values = []
    start = time.perf_counter()
    for value in values:
        insort(insort_values, value)
    insort_ms = (time.perf_counter() - start) * 1000

    block_values = BlockSortedList()
    start = time.perf_counter()
    for value in values:
        block_values.add(value)
    block_ms = (time.perf_counter() - start) * 1000

    print("50.000 phan tu")
    print("insort: %.1f ms" % insort_ms)
    print("danh sach chia khoi: %.1f ms" % block_ms)
