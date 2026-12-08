from typing import Annotated

import numpy as np
from numpy.typing import NDArray

Image = Annotated[
    NDArray[np.uint8], ("H", "W", "C")
]  # generic color image (HWC)
Mask = Annotated[NDArray[np.uint8], ("H", "W")]  # logical mask
