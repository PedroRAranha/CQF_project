#hackerrank.com/challenges/non-divisible-subset/problem

import math
import os
import random
import re
import sys

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        if l1 is None and l2 is None:
            return None
        lf = ListNode()
        if (l1.val + l2.val) >= 10:
            lf.val = (l1.val + l2.val) % 10
            lcarry = ListNode(val=1)
            lf.next = self.addTwoNumbers(lcarry, self.addTwoNumbers(l1.next, l2.next))
        else:
            lf.val = l1.val + l2.val
            lf.next = self.addTwoNumbers(l1.next, l2.next)
        return lf

l1 = [2,4,3]
l2 = [5,6,4]
sol = Solution()
#print(sol.addTwoNumbers(l1, l2))

#test = [[1,2],[2,5],[2,1],[1,2]]
test = [1,5,8,6,7,8,5,9,5]
#print(test)
uniq = list(set(test))
#print(uniq)

print(min(2,5))
a = 5
b = 2
if a > 2 and b > 2:
    print('deu certo')
else:
    print("ja era")