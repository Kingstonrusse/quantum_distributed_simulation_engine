from fastapi import FastAPI
from pydantic import BaseModel
from dsl.parser import parse_qdsl
from core.distributed import DistributedRunner
from vm.state_vector import StateVector
import numpy as np
import threading

app = FastAPI()
jobs = {}

class Job(BaseModel):
    name: str
    num_qubits: int
    program: str

def run_job(job:Job):
    gates = parse_qdsl(job.program)
    sv = StateVector(job.num_qubits)
    runner = DistributedRunner(job.num_qubits)
    runner.start()
    for g in gates:
        if g.name=="H":
            h = (1/np.sqrt(2))*np.array([[1,1],[1,-1]],dtype=np.complex128)
            U = 1
            for q in range(job.num_qubits):
                if q in g.qubits: U = np.kron(U,h)
                else: U = np.kron(U, np.eye(2))
            vec = runner.apply_unitary(U, sv.state)
            sv.state = vec
    runner.stop()
    jobs[job.name]["status"]="done"

@app.post("/submit")
def submit(j:Job):
    jobs[j.name] = {"status":"running"}
    t = threading.Thread(target=run_job, args=(j,))
    t.start()
    return {"status":"started"}

@app.get("/status/{name}")
def status(name:str):
    return jobs.get(name, {"status":"unknown"})
