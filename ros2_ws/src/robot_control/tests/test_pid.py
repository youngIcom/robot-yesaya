import pytest
from pid import PIDController

def test_first_step_no_derivative_kick():
    pid = PIDController(kp=2.0, ki=0.5, kd=1.0)
    output = pid.compute(setpoint=10.0, measured=0.0, dt=0.1)
    assert output == pytest.approx(20.5)

def test_invalid_dt_raised_value_error():
    pid = PIDController(kp=1.0, ki=0.1, kd=0.01)
    with pytest.raises(ValueError):
        pid.compute(setpoint=5.0, measured=0.0, dt=0.0)

def test_reset_clears_state():
    pid = PIDController(kp=1.0, ki=0.5, kd=0.1)
    pid.compute(setpoint=10.0, measured=0.0, dt=0.1)
    pid.reset()
    assert pid.integral == 0.0
    assert pid.prev_error is None

def test_anti_windup_clamps_integral():
    pid = PIDController(kp=1.0, ki=1.0, kd=0.0, integral_limit=5.0)
    for _ in range(10):
        pid.compute(setpoint=10.0, measured=0.0, dt=1.0)
    assert pid.integral == pytest.approx(5.0)