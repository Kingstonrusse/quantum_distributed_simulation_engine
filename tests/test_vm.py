from vm.state_vector import StateVector
import numpy as np

def test_h_on_zero():
    sv = StateVector(1)
    h = (1/np.sqrt(2))*np.array([[1,1],[1,-1]],dtype=complex)
    sv.apply_unitary(h, [0])
    p = sv.measure_prob(0)
    assert abs(p["0"]-0.5)<1e-6
    print("VM H gate test passed")

test_h_on_zero()
