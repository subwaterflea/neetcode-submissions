class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        tail = -1

        for i in range(len(arr) -1, -1, -1):
            head = arr[i]
            arr[i] = tail
            tail = max(head,tail)
        return arr
        