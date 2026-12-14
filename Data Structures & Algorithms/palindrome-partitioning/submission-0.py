class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []
        path = []

        def dfs(start):
            if start == len(s):
                ans.append(path.copy())
                return

            for end in range(start, len(s)):
                sub = s[start:end+1]

                if sub == sub[::-1]:
                    path.append(sub)
                    dfs(end + 1)
                    path.pop()
        dfs(0)
        return ans