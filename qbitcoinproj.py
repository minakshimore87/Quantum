from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.visualization import plot_histogram


from math import pi

def quantum_coin_toss(shots):

    qc = QuantumCircuit(1)

    qc.ry(pi / 2, 0) #rotation biased gate

#   qc.h(0) #hadamard

    qc.measure_all()

    sampler = StatevectorSampler()

    result = sampler.run([qc], shots=shots).result()

    counts = result[0].data.meas.get_counts()

    return counts

shots = int(input("Number of tosses: "))
counts = quantum_coin_toss(shots)
print(counts)

heads = counts.get("0", 0)
tails = counts.get("1", 0)

print("-" * 30)
print("Quantum Coin Toss")
print("-" * 30)

print(f"Heads : {heads}")
print(f"Tails : {tails}")

print("-" * 30)

print(counts)
plot_histogram(counts)

#plt.show()
