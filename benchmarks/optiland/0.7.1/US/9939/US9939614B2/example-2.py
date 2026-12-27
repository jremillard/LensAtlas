"""US9939614B2/example-2: miniature camera lens, 6 elements, 4.45 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.45 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.984, 0.813, (1.5346, 56.1)),  # 1
    (2.544, 0.25, None),  # 2: stop
    (4.699, 0.601, (1.5346, 56.1)),
    (-2.84, 0.05, None),
    (-11.048, 0.424, (1.6355, 23.9)),  # 5
    (5.683, 0.453, None),
    (-1.587, 0.39, (1.5346, 56.1)),
    (-1.781, 0.049, None),
    (2.374, 0.283, (1.5346, 56.1)),
    (1.938, 0.222, None),  # 10
    (2.837, 1.371, (1.6142, 26)),
    (2.773, 0.25, None),
    (INF, 0.2, (1.5168, 64.2)),
    (INF, 0.656, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.562e-03, -5.283e-03, -6.019e-03, 1.512e-02, -2.132e-02, 1.176e-02, -2.562e-03),
    2: (0.0, 7.151e-03, -2.59e-02, -1.896e-03, 7.062e-03, -2.034e-02, -6.137e-02, 7.709e-02),
    3: (0.0, -6.912e-03, 7.562e-02, -3.139e-01, 4.38e-01, -2.477e-01, -4.975e-02, 5.729e-02),
    4: (0.0, 2.189e-02, -1.271e-01, 9.746e-02, -7.408e-02, 4.872e-02, -8.073e-04, -2.966e-02),
    5: (0.0, -3.905e-02, -1.496e-01, 1.412e-01, -8.861e-02, -3.623e-02, 1.304e-01, -8.493e-02),
    6: (0.0, -5.584e-02, -3.533e-03, -1.964e-02, 1.995e-02, -4.134e-03, -5.348e-03, 2.536e-03),
    7: (0.0, 6.106e-02, -1.07e-02, 1.031e-02, 9.566e-03, -5.906e-04, -1.078e-04, -3.008e-04),
    8: (0.0, -2.294e-02, 9.575e-03, 7.558e-03, 4.687e-03, 1.223e-03, -1.305e-04, -3.746e-04),
    9: (0.0, -6.166e-02, -2.713e-02, 1.008e-02, -2.386e-04, -6.953e-04, -6.361e-05, 4.752e-05),
    10: (0.0, -8.046e-02, -8.611e-03, 4.902e-03, -1.101e-03, -5.329e-05, -3.142e-05, 3.517e-06),
    11: (0.0, -1.145e-01, 3.473e-02, -4.742e-03, -4.263e-04, -4.328e-05, 4.462e-05, -5.887e-06),
    12: (0.0, -6.424e-02, 9.466e-03, -1.069e-03, -1.307e-05, 9.654e-06, 2.331e-07, -1.228e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939614B2/example-2")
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
