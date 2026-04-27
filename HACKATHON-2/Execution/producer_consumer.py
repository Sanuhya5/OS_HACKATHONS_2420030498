#Import + Shared Buffer
import threading, time, random
buffer = []
max_size = 5


#Add Synchronization
mutex = threading.Lock()
empty = threading.Semaphore(max_size)
full = threading.Semaphore(0)
condition = threading.Condition(mutex)


#Producer Function
def producer(pid):
    for i in range(5):
        item = f"P{pid}-{i}"
        time.sleep(random.uniform(0.5, 1.5))

        empty.acquire()

        with condition:
            buffer.append(item)
            print(f"[PRODUCER {pid}] Produced {item} | Buffer: {buffer}")
            condition.notify_all()

        full.release()


#Consumer Function
def consumer(cid):
    for i in range(5):
        time.sleep(random.uniform(1, 2))

        full.acquire()

        with condition:
            item = buffer.pop(0)
            print(f"[CONSUMER {cid}] Consumed {item} | Buffer: {buffer}")
            condition.notify_all()

        empty.release()


#Create Threads
producers = [threading.Thread(target=producer, args=(i,)) for i in range(2)]
consumers = [threading.Thread(target=consumer, args=(i,)) for i in range(2)]


#Start + Join
for p in producers: p.start()
for c in consumers: c.start()

for p in producers: p.join()
for c in consumers: c.join()

print("Execution Completed")