class Solution:
    def numberOfPowerfulInt(self, L: int, R: int, limit: int, s: str) -> int:
        limit = min(max(limit, 0), 9)
        n = len(s)
        s_val = int(s)
        
        total_len = len(str(R))
        k = total_len - n
        D = limit + 1

        if any(int(c) > limit for c in s):
            return 0

        def count_pref(P):
            if k == 0:
                return 1 if P >= 0 else 0
            if P < 0:
                return 0
            if P >= 10**k:
                return D**k

            digits = str(P).zfill(k)
            ans = 0
            for i, ch in enumerate(digits):
                d = int(ch)
                if d > limit:
                    ans += D ** (k - i - 1) * (limit + 1)
                    return ans
                ans += d * (D ** (k - i - 1))
            return ans + 1

        def count(x):
            if x < 0:
                return 0
            s_x = str(x).zfill(total_len)
            pref = int(s_x[:k]) if k > 0 else 0
            suff = int(s_x[k:])
            P = pref if suff >= s_val else pref - 1
            return count_pref(P)

        return count(R) - count(L - 1)
