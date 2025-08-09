import multiprocessing as mp
import numpy as np
import pickle

def worker_process(q_in, q_out):
    while True:
        task = q_in.get()
        if task is None:
            break
        if task["type"]=="apply":
            U = task["U"]
            state = task["state"]
            # apply unitary locally (task gets full state for prototype)
            new = U.dot(state)
            q_out.put(pickle.dumps(new))
    q_out.put(b"done")

class DistributedRunner:
    def __init__(self, num_qubits:int, workers:int=2):
        self.num_qubits = num_qubits
        self.workers = workers
        self.qs = []
        self.ps = []

    def start(self):
        self.manager = mp.Manager()
        self.q_in = self.manager.Queue()
        self.q_out = self.manager.Queue()
        self.p = mp.Process(target=worker_process, args=(self.q_in, self.q_out))
        self.p.start()

    def apply_unitary(self, U, state):
        self.q_in.put({"type":"apply","U":U,"state":state})
        res = self.q_out.get()
        return pickle.loads(res)

    def stop(self):
        self.q_in.put(None)
        self.p.join()
