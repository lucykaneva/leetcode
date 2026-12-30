class Solution(object):
    def topKFrequent(self, words, k):
        counter = {}

        for w in words:
            if w not in counter:
                counter[w] = 0
            counter[w] += 1

        buckets = [[] for _ in range(len(words) + 1)]

        for word, freq in counter.items():
            buckets[freq].append(word)

        answ = []

        for i in range(len(buckets) - 1, 0, -1):
            buckets[i].sort()

            for word in buckets[i]:
                answ.append(word)

                if len(answ) == k:
                    return answ

        return answ