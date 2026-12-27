"""USRE46066E/example-4: miniature camera lens, 5 elements, 3.85 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.85 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.496, 0.563, (1.5346, 56)),  # 1: stop
    (11.052, 0.054, None),
    (4.359, 0.318, (1.6354, 23.9)),
    (2.129, 0.403, None),
    (25.104, 0.428, (1.5346, 56)),  # 5
    (100.397, 0.488, None),
    (-5.675, 0.357, (1.5346, 56)),
    (-5.99, 0.05, None),
    (1.432, 0.706, (1.5346, 56)),
    (1.176, 0.23, None),  # 10
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.655, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.168e-03, -4.526e-02, 1.12e-01, -1.002e-01, 0.0, 0.0, 0.0),
    2: (0.0, -2.877e-01, 7.705e-01, -9.423e-01, 3.788e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.725e-01, 1.047e+00, -1.321e+00, 6.019e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.76e-01, 5.612e-01, -7.063e-01, 3.859e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.054e-01, 1.634e-01, -1.966e-01, 1.934e-01, -4.027e-02, -7.78e-02, 7.807e-02),
    6: (0.0, -1.488e-01, 8.112e-02, -2.722e-01, 5.006e-01, -4.126e-01, 1.597e-01, -1.423e-02),
    7: (0.0, 3.653e-01, -4.62e-01, 3.053e-01, -1.135e-01, -4.476e-03, 1.471e-02, -2.496e-03),
    8: (0.0, 7.807e-02, 3.337e-02, -7.124e-02, 3.117e-02, -7.628e-03, 1.616e-03, -2.088e-04),
    9: (-1.19, -4.506e-01, 2.282e-01, -5.418e-02, 2.248e-03, 1.456e-03, -1.64e-04, -1.308e-05),
    10: (-3.033, -2.109e-01, 1.145e-01, -4.591e-02, 1.134e-02, -1.665e-03, 1.403e-04, -6.039e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE46066E/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
