from dataclasses import dataclass
from typing import List

@dataclass
class Gate:
    name: str
    qubits: List[int]
    params: List[float]

def parse_qdsl(text: str):
    gates = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        name = parts[0].upper()
        qubits = []
        params = []
        for p in parts[1:]:
            try:
                q = int(p); qubits.append(q)
            except:
                try:
                    params.append(float(p))
                except:
                    pass
        gates.append(Gate(name, qubits, params))
    return gates
