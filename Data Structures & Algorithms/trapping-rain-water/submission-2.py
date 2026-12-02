class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        total = 0
        l, r = 0, len(height) - 1

        Lmax, Rmax = height[l], height[r]

        while l < r:
            if Lmax < Rmax:
                l += 1
                Lmax = max(Lmax, height[l])
                total += Lmax - height[l]
            else:
                r -= 1
                Rmax = max(Rmax, height[r])
                total += Rmax - height[r]
        return total