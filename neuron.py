class Neuron:
  def __init__(self, v_rest=-70.0, v_threshold=-55.0, v_reset=-75.0, tau=20.0, refractory=2.0):
    self.v_rest = v_rest      # 휴지막전위: 아무 입력 없을 때 돌아가는 전압
    self.v_threshold = v_threshold  # 임계값: 여기 닿으면 발화
    self.v_reset = v_reset  # 발화 직후 떨어지는 전압
    self.tau = tau  # 누출 시간상수: 클수록 천천히 새어 나감
    self.refractory = refractory # 불응기 길이

    self.v = v_rest # 현재 막전위. 처음엔 휴지 상태
    self.refractory_left = 0.0    # 남은 불응기 시간
    self.spike_times = []   # 발화한 시간 기록


  def step(self, t, dt, drive=0.0, pulse=0.0):
    # 1) 불응기 중이면 아무것도 안 하고 시간만 줄인다
    if self.refractory_left > 0:
        self.refractory_left -= dt
        return False

    # 2) 누출: 막전위가 목표값 쪽으로 조금씩 끌려간다
    target = self.v_rest + drive
    self.v += (target - self.v) * (dt / self.tau)

    # 3) 순간 입력: 다른 뉴런의 스파이크가 도착한 것
    self.v += pulse

    # 4) 임계값을 넘으면 발화
    if self.v >= self.v_threshold:
       self.spike_times.append(t)
       self.v = self.v_reset
       self.refractory_left = self.refractory
       return True

    return False