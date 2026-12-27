"""US9285568B2/example-6: miniature camera lens, 6 elements, 3.707 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.707 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.61, 0.342, (1.5346, 56.27)),  # 1: stop
    (5.031, 0.12, None),
    (10.993, 0.36, (1.5346, 56.27)),
    (-12.516, 0.134, None),
    (-169.966, 0.355, (1.6349, 23.89)),  # 5
    (3.772, 0.4, None),
    (12.093, 0.4, (1.6349, 23.89)),
    (6.045, 0.22, None),
    (3.363, 0.533, (1.5346, 56.27)),
    (-2.1, 0.488, None),  # 10
    (-3.288, 0.41, (1.5346, 56.27)),
    (2.121, 0.21, None),
    (INF, 0.1, (1.5168, 64.19)),
    (INF, 0.487, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (0.316839, 0.0, -1.87195e-02, 0.0, 1.66215e-02, 0.0, -9.00208e-02, 0.0, 1.14102e-01, 0.0, -7.75791e-02),
    4: (0.0, 0.0, -7.39562e-02, 0.0, -2.44559e-03, 0.0, -6.95832e-02, 0.0, 7.59247e-02, 0.0, -4.465e-02),
    5: (13.014, 2.0132e-02, -1.70256e-01, -1.22442e-01, 7.69139e-01, -1.49805e+00, 1.35601e+00, -5.21483e-01, 5.96035e-02, 0.0, 0.0),
    6: (0.0, -1.05266e-02, -2.10485e-02, -3.95751e-02, 1.55226e-02, 9.30648e-02, 4.53559e-02, -2.2231e-01, 1.41687e-01, 0.0, 0.0),
    7: (23.746, -8.9307e-03, -7.19393e-02, -6.98861e-02, 1.28727e-01, 9.55778e-02, -3.00233e-01, 2.34204e-01, -6.9244e-02, 0.0, 0.0),
    8: (0.0, -2.233e-02, -1.95224e-01, 1.13223e-01, -4.5551e-02, -1.04701e-02, 3.68069e-02, 1.25149e-02, -1.52068e-02, 0.0, 0.0),
    9: (0.0, -4.635e-02, -5.47484e-02, 6.76946e-02, -6.80409e-02, -1.52268e-03, 1.29869e-02, 1.20921e-02, -4.50573e-03, -3.32128e-03, 1.10161e-03),
    10: (0.0, -3.37077e-02, 1.43402e-01, 1.06457e-02, -2.80281e-02, -3.20247e-03, 1.47781e-03, 1.27412e-03, 3.55114e-04, -1.7031e-04, -5.93866e-05),
    11: (-0.689277, -1.1174e-01, 2.43653e-02, 3.28991e-02, 7.2383e-03, -3.80416e-03, -1.84683e-03, -1.73216e-04, 2.34755e-04, 0.0, 0.0),
    12: (-72.6036, 2.59711e-01, -4.27961e-01, 2.67626e-01, -6.35521e-02, -4.77459e-03, 3.18819e-03, 2.64097e-04, -1.19845e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285568B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
