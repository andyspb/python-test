#!/usr/bin/env python
from threading import Thread
from time import sleep


def sleepSort(values):
    """Sleep for each value in seconds. Close delays may finish out of order."""
    result = []

    def append_after_delay(value):
        sleep(value)
        result.append(value)

    threads = [Thread(target=append_after_delay, args=(v,)) for v in values]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return result


if __name__ == "__main__":
    print("Sleep sort result -", sleepSort([3, 2, 1, 2]))
