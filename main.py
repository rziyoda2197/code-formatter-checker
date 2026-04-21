import threading
import time

class DeadlockDetector:
    def __init__(self):
        self.locks = {}

    def acquire(self, lock_name):
        if lock_name not in self.locks:
            self.locks[lock_name] = threading.Lock()
        self.locks[lock_name].acquire()

    def release(self, lock_name):
        self.locks[lock_name].release()

    def detect_deadlock(self):
        for lock in self.locks.values():
            if lock.locked():
                print(f"Deadlock detected: {lock}")

class ThreadWithLocks(threading.Thread):
    def __init__(self, name, deadlock_detector):
        super().__init__()
        self.name = name
        self.deadlock_detector = deadlock_detector

    def run(self):
        lock1 = "lock1"
        lock2 = "lock2"

        self.deadlock_detector.acquire(lock1)
        print(f"{self.name} acquired lock1")

        time.sleep(1)

        self.deadlock_detector.acquire(lock2)
        print(f"{self.name} acquired lock2")

        self.deadlock_detector.release(lock1)
        self.deadlock_detector.release(lock2)

        self.deadlock_detector.detect_deadlock()

def main():
    deadlock_detector = DeadlockDetector()

    thread1 = ThreadWithLocks("Thread1", deadlock_detector)
    thread2 = ThreadWithLocks("Thread2", deadlock_detector)

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()

if __name__ == "__main__":
    main()
```

Kodda deadlockni aniqlash uchun deadlock_detector klassi yaratildi. Ushbu klassda locks ro'yxati saqlanadi va deadlockni aniqlash uchun detect_deadlock metodi mavjud. ThreadWithLocks klassida har bir oyna uchun ikkita lockni olgan va keyin ozgartirgan holda deadlockni aniqlash uchun deadlock_detector klassidan foydalaniladi.
