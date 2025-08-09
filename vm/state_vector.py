import numpy as np
from typing import List

class StateVector:
    def __init__(self, num_qubits:int):
        self.n = num_qubits
        self.size = 1 << num_qubits
        self.state = np.zeros(self.size, dtype=np.complex128)
        self.state[0] = 1.0

    def apply_unitary(self, U, targets:List[int]):
        # naive full-state application
        self.state = U.dot(self.state)

    def measure_prob(self, qubit:int):
        p0 = sum(abs(self.state[i])**2 for i in range(self.size) if ((i>>qubit)&1)==0)
        return {"0":p0, "1":1-p0}
