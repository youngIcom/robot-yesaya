class PIDController:
    def __init__(self,kp: float,ki: float,kd: float, integral_limit: float | None = None
    ):
        if integral_limit is not None and integral_limit < 0:
            raise ValueError("integral_limit harus > 0")
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral_limit = integral_limit
        self.integral = 0.0
        self.prev_error: float | None = None

    def reset(self) -> None:
        self.integral = 0.0
        self.prev_error = None

    def compute(self, setpoint: float, measured: float, dt: float) -> float:
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = setpoint - measured
        self.integral += error * dt
        if self.integral_limit is not None:
            self.integral = max(-self.integral_limit, min(self.integral, self.integral_limit))
        # derivative = (error - self.prev_error) / dt
        
        derivative = 0.0 if self.prev_error is None else (error - self.prev_error) / dt

        output = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
        self.prev_error = error
        return output


if __name__ == "__main__":
    pid = PIDController(kp=1.2, ki=0.4, kd=0.05)
    setpoint = 10.0
    measured = 0.0
    dt = 0.1

    for step in range(5):
        control = pid.compute(setpoint, measured, dt)
        measured += control * dt  # simulasi plant sederhana
        print(f"Step {step + 1}: output={control:.3f}, measured={measured:.3f}")