class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_eating_speed = r

        while l <= r:
            m = (l + r) // 2

            total_hours = 0
            for pile in piles:
                total_hours += math.ceil(pile/m)
            
            if total_hours > h:
                l = m+1
            elif total_hours <= h:
                r = m-1
                min_eating_speed = min(min_eating_speed, m)
            else:
                break
        
        return min_eating_speed