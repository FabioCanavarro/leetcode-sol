class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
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
            for _ in range(j):
                next(it)
            return next(it)
        return generate(rowIndex)
        
        
 