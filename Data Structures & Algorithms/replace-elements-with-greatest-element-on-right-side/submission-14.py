class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        # arr = [2,4,5,3,1,2]

        head = 0
        tail = -1

        for i in range(len(arr) -1, -1, -1):
            head = arr[i]
            arr[i] = tail
            tail = max(head, tail)
        return arr


        