#!/usr/bin/env python
from multiprocessing.pool import ThreadPool
from time import sleep


def _delayed(value):
    sleep(value)
    return value


def sleepSort(values):
    """Return values in wake-up order. Close delays may finish out of order."""
    if not values:
        return []
    with ThreadPool(len(values)) as pool:
        return list(pool.imap_unordered(_delayed, values))


if __name__ == "__main__":
    print("Sleep sort result -", sleepSort([4, 2, 1, 2]))
