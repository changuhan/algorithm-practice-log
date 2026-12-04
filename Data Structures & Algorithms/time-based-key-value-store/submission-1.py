class TimeMap:
    def __init__(self):
        self.store = {}   # key → list of (timestamp, value)

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.store.get(key, [])
        left, right = 0, len(values) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2
            if values[mid][0] <= timestamp:   # this time is OK
                result = values[mid][1]       # remember it
                left = mid + 1                # but look for a later one
            else:                             # this time is too late
                right = mid - 1

        return result