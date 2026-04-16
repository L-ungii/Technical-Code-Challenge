import math
from typing import List

class WeightedAverage:
    """
    A class to compute the weighted moving average of the last N values.
    """
    def __init__(self, w: List[float]):
        """
        Initialize the WeightedAverage object.

        Args:
            w (List[float]): list of weights.
        """
        self.w = w
        self.n = len(w)
        self.values = []

    def process(self, x: float) -> float:
        """
        Process a new value and compute the weighted average.

        Args:
            x (float): The new input vaule.

        Returns:
            float: The weighted average of the last n values,
                    or None if insufficient data.
        """
        self.values.append(x)

        if len(self.values) > self.n:
            self.values.pop()
        
        if len(self.values) < self.n:
            return None
        
        total = 0
        for i in range(self.n):
            total += self.w[i] * self.values[i]

        return total / self.n

# Test with moving average (all weights = 1)
print("\n--- Moving Average Test (weights all 1) ---")
w_ma = [1, 1, 1, 1, 1]
wa_ma = WeightedAverage(w_ma)

 # Generate sine wave and process
for i in range(10):
    signal = math.sin(i * 0.5)
    avg = wa_ma.process(signal)
    print(f"x={signal}, moving avg={avg}")