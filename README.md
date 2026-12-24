# Hydraulic-Servo Actuator Dynamics

A small Python study of a commanded control-surface deflection passing through a second-order actuator with acceleration, rate, and travel limits. It isolates the actuator behavior that a flight-control simulation must account for when a commanded surface cannot move instantly.

![Commanded and actual actuator response](docs/actuator_animation.gif)

## Model

The state is `[δ, δ̇]`, with command `δ_cmd`. Before limits, the acceleration is

```text
δ̈ = -2 ζ ω₀ δ̇ + ω₀² (δ_cmd - δ)
```

The implementation limits acceleration before integrating rate, then limits rate and position. These are phenomenological constraints: the repository does not model hydraulic pressure, servo-valve flow, aerodynamic hinge moment, friction, or load-dependent force. Its coefficients have not been identified against hardware.

## Reproduce

```bash
git clone https://github.com/hunkarsuci/Hydraulic-Servo-Actuator-Dynamics.git
cd Hydraulic-Servo-Actuator-Dynamics
python -m pip install -r requirements.txt
python simulation.py
python animate_actuator.py --save actuator_animation.gif --no-show --playback-speed 0.25
```

`simulation.py` plots command and response. `animate_actuator.py` offers a synchronized actuator sketch and time history; run `python animate_actuator.py --help` for command, duration, frame rate, and playback controls.

## Checks and next measurements

The GitHub Actions [workflow](.github/workflows/python-app.yml) runs the repository's tests and a simulation smoke run. Those checks establish basic execution and modeled limit behavior, not agreement with a physical actuator. A useful next comparison would sweep step amplitudes and frequencies, report rise time, overshoot, and saturation dwell, then fit the model to measured displacement and rate.

## Scope

This is a control-system teaching model. It has no flight-envelope scheduling, sensor model, closed-loop aircraft integration, or hardware validation. See [`actuator_model.py`](actuator_model.py), [`simulation.py`](simulation.py), and [`animate_actuator.py`](animate_actuator.py) for the model and experiments. Licensed under [MIT](LICENSE).

Run `python evaluate_response.py` for step rise time and overshoot, sinusoidal peak-to-peak amplitude ratios, and position-limit release on reversal. These are nonlinear simulated response measurements, not a hardware frequency-response identification.
