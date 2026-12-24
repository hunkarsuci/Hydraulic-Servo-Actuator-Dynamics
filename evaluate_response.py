"""Reproducible simulated step and sinusoidal response measurements."""
import numpy as np
from actuator_model import HydraulicActuator


def main():
    dt = .001
    for amplitude in (1., 10., 25.):
        plant = HydraulicActuator(dt=dt)
        y = np.array([plant.step(amplitude) for _ in range(2000)])
        low = np.flatnonzero(y >= .1 * amplitude)
        high = np.flatnonzero(y >= .9 * amplitude)
        rise = (high[0] - low[0]) * dt if len(low) and len(high) else float("nan")
        overshoot = max(0., (y.max() / amplitude - 1) * 100)
        print(f"Step {amplitude}: rise={rise:.4f} s, overshoot={overshoot:.3f}%")
    for frequency in (1., 5., 10., 20.):
        plant = HydraulicActuator(dt=dt)
        t = np.arange(0., 10. / frequency, dt)
        input_signal = np.sin(2 * np.pi * frequency * t)
        y = np.array([plant.step(u) for u in input_signal])
        tail = t >= 5. / frequency
        ratio = np.ptp(y[tail]) / np.ptp(input_signal[tail])
        print(f"Sinusoid {frequency} Hz: peak-to-peak gain={ratio:.4f}")
    for _ in range(1000):
        plant.step(1000.)
    for index in range(1000):
        plant.step(-1000.)
        if plant.x[0] < plant.max_deflection - 1e-9:
            print(f"Time to leave positive position limit on reversal: {(index+1)*dt:.4f} s")
            break


if __name__ == "__main__":
    main()
