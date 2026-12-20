#!/usr/bin/env python
from threading import Timer


def sleepSort(values):
    """Sleep for each value in seconds. Close delays may finish out of order."""
    result = []
    timers = [Timer(v, result.append, (v,)) for v in values]
    for timer in timers:
        timer.start()
    for timer in timers:
        timer.join()
    return result


if __name__ == "__main__":
    print("Sleep sort result -", sleepSort([3, 2, 4, 7, 3, 6, 8, 1]))
