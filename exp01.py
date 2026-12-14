from neuron import Neuron

# 실험 A: 약한 입력
n = Neuron()
for t in range(200):
  n.step(t, 1.0, drive=10.0)
print("A 최종 막전위:", round(n.v, 2), "발화:", n.spike_times)

# 실험 B: 강한 입력
n = Neuron()
for t in range(200):
  n.step(t, 1.0, drive=20.0)
print("B 최종 막전위:", round(n.v, 2), "발화:", n.spike_times)