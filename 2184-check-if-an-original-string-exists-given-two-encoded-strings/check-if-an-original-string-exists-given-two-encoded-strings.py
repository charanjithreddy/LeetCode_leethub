class Solution(object):
    def possiblyEquals(self, s1, s2):
        mem = {}
        def dfs(p1, p2, diff):
            if (p1, p2, diff) in mem:
                return mem[(p1,p2,diff)]
            if p1 == len(s1) and diff > 0: 
                mem[(p1, p2, diff)] = False
                return False 
            if p2 == len(s2) and diff < 0: 
                mem[(p1, p2, diff)] = False
                return False
            if p1 > len(s1) or p2 > len(s2): 
                mem[(p1, p2, diff)] = False
                return False
            if diff > 0: 
                if p1 < len(s1): 
                    if not s1[p1].isdigit(): 
                        return dfs(p1+1, p2, diff-1)
            if diff < 0: 
                if p2  < len(s2):
                    if not s2[p2].isdigit():
                        return dfs(p1, p2+1, diff+1)
            if p1 < len(s1) and s1[p1].isdigit():
                n = 0
                t = p1
                while t < len(s1) and s1[t].isdigit():
                    n = n*10 + int(s1[t])
                    t += 1
                    if dfs(t, p2, diff-n):
                        return True
                mem[(p1, p2, diff)] = False
                return False
            if p2 < len(s2) and s2[p2].isdigit():
                n = 0
                t = p2
                while t < len(s2) and s2[t].isdigit():
                    n = n*10 + int(s2[t])
                    t += 1
                    if dfs(p1, t, diff+n):
                        return True
                mem[(p1, p2, diff)] = False
                return False
            if p1 < len(s1) and p2 < len(s2) and s1[p1] != s2[p2]: 
                mem[(p1, p2, diff)] = False
                return False
            if dfs(p1+1, p2+1, diff):
                return True 
            result = ( diff == 0 and p1 == len(s1) and p2 == len(s2))
            mem[(p1, p2, diff)] = result
            return result
        return dfs(0,0,0)

