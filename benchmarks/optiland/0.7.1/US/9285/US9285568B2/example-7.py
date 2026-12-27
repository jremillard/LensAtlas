"""US9285568B2/example-7: miniature camera lens, 6 elements, 3.705 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.705 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.397, 0.342, (1.5346, 56.27)),  # 1: stop
    (268.329, 0.1, None),
    (-9.769, 0.36, (1.5346, 56.27)),
    (-1.962, 0.134, None),
    (-4.503, 0.355, (1.6068, 27.03)),  # 5
    (3.006, 0.4, None),
    (9.854, 0.4, (1.6068, 27.03)),
    (3.185, 0.22, None),
    (2.143, 0.533, (1.5346, 56.27)),
    (-2.108, 0.488, None),  # 10
    (-15.319, 0.41, (1.5346, 56.27)),
    (1.848, 0.3, None),
    (INF, 0.1, (1.5168, 64.19)),
    (INF, 0.727, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (0.316839, 0.0, -8.70628e-02, 0.0, 4.68659e-02, 0.0, -2.55961e-01, 0.0, 1.28446e-01, 0.0, -2.06033e-02),
    2: (0.0, 0.0, -1.1432e-01, 0.0, -2.67692e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 0.0, -7.14355e-02, 0.0, 1.00233e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.0, 1.8725e-01, 0.0, -3.25994e-01, 0.0, 3.99507e-01, 0.0, -3.25519e-01, 0.0, 1.30726e-01),
    5: (13.014, 9.52732e-02, 5.10514e-02, -2.87675e-01, 6.55982e-01, -1.47006e+00, 1.44305e+00, -5.10658e-01, 5.81705e-02, 0.0, 0.0),
    6: (0.0, 3.182e-02, 2.47567e-02, -1.34632e-01, -6.39464e-02, 8.90681e-02, 1.15726e-01, -1.7608e-01, 6.8335e-02, 0.0, 0.0),
    7: (23.746, -5.09249e-02, 1.44281e-02, -1.13451e-01, 1.642e-01, 1.10297e-01, -3.20437e-01, 2.13214e-01, -5.34366e-02, 0.0, 0.0),
    8: (0.0, -1.14243e-01, -1.94783e-01, 1.56228e-01, -4.37973e-02, -1.36032e-02, 3.71313e-02, 1.33036e-02, -1.51312e-02, 0.0, 0.0),
    9: (0.0, -1.30189e-01, -7.20036e-02, 9.98511e-02, -6.13733e-02, -1.03802e-02, 8.44528e-03, 1.32898e-02, -2.41016e-03, -2.68557e-03, 3.51083e-04),
    10: (0.0, -9.79034e-02, 2.14331e-01, -9.54649e-03, -3.0868e-02, -5.97617e-04, 2.74924e-03, 1.33864e-03, 3.59753e-05, -3.00466e-04, -1.63306e-05),
    11: (-0.689277, -1.55229e-01, 8.16142e-02, 3.47038e-03, -2.2118e-04, -1.60901e-03, -2.4464e-04, 9.51857e-05, 1.12225e-05, 0.0, 0.0),
    12: (-72.6036, 3.68148e-01, -5.5992e-01, 3.34159e-01, -7.56377e-02, -7.42119e-03, 4.05769e-03, 6.46017e-04, -2.39509e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285568B2/example-7")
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
