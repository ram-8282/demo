class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq={}
        for i in edges:
            for j in i:
                freq[j]=freq.get(j,0)+1
        for node in freq:
            if freq[node]>1:
                return node
    
        