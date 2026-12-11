class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        def pascal():
            past = [1]
            yield past
            past = [1,1]
            i = len(past)
            a = []
            while True:
                a.append(1)
                for j in range(1, i-1):
                    a.append(past[j] + past[j-1])
                a.append(1)
                past = a
                i+=1
                yield a
                a = []
        
        def generate(j):
            it = pascal()
            a = []
            for _ in range(j):
                a.append(next(it))
            return a
        
        return generate(numRows)
        
 