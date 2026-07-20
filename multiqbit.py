from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(2)

#qc.h([0,1])
qc.cx(0,1)

qc.measure_all()

sampler = StatevectorSampler()

result = sampler.run([qc], shots=100).result()

counts = result[0].data.meas.get_counts()

print(counts)