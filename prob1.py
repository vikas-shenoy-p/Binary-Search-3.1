class Solution:
    def optimalAirRoute(self, forward, backward, target):

        # Method 1 - Brute force: try every forward/backward pair
        # TC - O(m*n)
        # SC - O(1) extra (not counting the output)
        # best = float('-inf')
        # res = []
        # for fid, fd in forward:
        #     for bid, bd in backward:
        #         s = fd + bd
        #         if s > target:
        #             continue
        #         if s > best:                    # a new best: start over
        #             best = s
        #             res = [[fid, bid]]
        #         elif s == best:                 # a tie: add it
        #             res.append([fid, bid])
        # return res

        # Method 2 - Sort both + two pointers
        # TC - O(m log m + n log n) to sort, then O(m + n) for the scan
        # SC - O(m + n) for the sorted copies
        # forward = sorted(forward, key=lambda x: x[1])
        # backward = sorted(backward, key=lambda x: x[1])
        # i, j = 0, len(backward) - 1             # the shortest forward, the longest backward
        # best = float('-inf')
        # res = []
        # while i < len(forward) and j >= 0:
        #     s = forward[i][1] + backward[j][1]
        #     if s > target:
        #         j -= 1                          # too long: use a shorter backward
        #     else:
        #         if s > best:                    # a new best: reset
        #             best = s
        #             res = []
        #         if s == best:                   # every backward with the same distance
        #             k = j
        #             while k >= 0 and backward[k][1] == backward[j][1]:
        #                 res.append([forward[i][0], backward[k][0]])
        #                 k -= 1
        #         i += 1                          # try a longer forward
        # return res

        # Method 3 - Sort backward + binary search (floor, save-the-answer style)
        # TC - O(n log n) to sort + O(m log n) for the searches = O((m + n) log n)
        # SC - O(n) for the sorted copy
        backward = sorted(backward, key=lambda x: x[1])
        best = float('-inf')
        res = []

        for fid, fd in forward:
            need = target - fd

            # floor: the last backward with distance <= need
            low, high = 0, len(backward) - 1
            idx = -1
            while low <= high:
                mid = low + (high - low) // 2
                if backward[mid][1] <= need:
                    idx = mid                   # it works, but look RIGHT for a longer one
                    low = mid + 1
                else:
                    high = mid - 1
            if idx == -1:
                continue                        # no backward route fits with this forward route

            s = fd + backward[idx][1]
            if s > best:                        # a new best: reset
                best = s
                res = []
            if s == best:
                k = idx                         # idx is the rightmost copy, so walk left
                while k >= 0 and backward[k][1] == backward[idx][1]:
                    res.append([fid, backward[k][0]])
                    k -= 1
        return res
