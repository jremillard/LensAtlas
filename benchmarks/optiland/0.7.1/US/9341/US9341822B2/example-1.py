"""US9341822B2/example-1: miniature camera lens, 6 elements, 4.72 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.72 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.54, 0.322, (1.5346, 56.1)),  # 1
    (2.678, 0.112, None),  # 2: stop
    (2.631, 0.705, (1.5346, 56.1)),
    (-3.753, 0.03, None),
    (13.124, 0.25, (1.6355, 24)),  # 5
    (2.91, 0.954, None),
    (-2.274, 0.465, (1.5346, 56.1)),
    (-1.665, 0.128, None),
    (2.594, 0.6, (1.6142, 26)),
    (2.271, 0.415, None),  # 10
    (-2.621, 0.49, (1.5346, 56.1)),
    (-43.371, 0.04, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.818, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.594e-02, -4.958e-03, -6.808e-02, 4.724e-02, 7.098e-05, -1.463e-02, 4.207e-03),
    2: (0.0, -8.107e-02, -9.566e-02, -2.004e-02, 2.865e-02, 5.229e-02, -5.644e-02, 1.381e-02),
    3: (0.0, 3.973e-02, -5.155e-02, 1.13e-03, 6.108e-03, 1.955e-02, -1.407e-02, -9.526e-04),
    4: (0.0, 3.136e-02, -2.899e-03, 2.852e-03, -1.87e-02, 4.596e-03, -7.942e-05, -5.084e-04),
    5: (0.0, -1.519e-01, 2.58e-02, -4.738e-04, 1.868e-03, 1.413e-02, -9.547e-03, 2.189e-03),
    6: (0.0, -1.511e-01, 4.516e-02, -1.755e-03, 2.979e-04, -4.743e-03, 7.871e-03, -2.368e-03),
    7: (0.0, 1.374e-01, -9.27e-02, 7.188e-02, -7.831e-02, 5.426e-02, -2.37e-02, 3.688e-03),
    8: (0.0, 7.577e-02, 2.107e-02, -4.554e-03, 2.116e-03, -5.293e-03, 1.77e-03, 2.075e-05),
    9: (0.0, -1.573e-01, 3.006e-02, 2.872e-03, -7.123e-03, 1.359e-03, 2.254e-04, -5.339e-05),
    10: (0.0, -1.77e-01, 4.465e-02, -1.142e-02, 1.116e-03, 2.618e-04, -6.69e-05, 3.254e-06),
    11: (0.0, -1.005e-02, 1.677e-02, -3.286e-03, 5.634e-04, -7.823e-05, 2.687e-06, 3.551e-07),
    12: (0.0, -3.064e-02, 2.21e-02, -5.737e-03, 5.547e-04, 1.202e-05, -5.825e-06, 2.882e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341822B2/example-1")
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
