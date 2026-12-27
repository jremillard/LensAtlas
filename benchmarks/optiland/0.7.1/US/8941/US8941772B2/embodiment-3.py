"""US8941772B2/embodiment-3: miniature camera lens, 4 elements, 1.74 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.74 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.86, 0.28, (1.5346, 56.16)),  # 1: stop
    (2.211, 0.115, None),
    (1.098, 0.2, (1.5346, 56.16)),
    (1.098, 0.202, None),
    (-1.502, 0.378, (1.5346, 56.16)),  # 5
    (-0.391, 0.02, None),
    (104.897, 0.261, (1.5346, 56.16)),
    (0.452, 0.12, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.415, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.025, 2.177e-01, -8.872e-01, -7.061e+00, -1.026e+01, 0.0, 0.0, 0.0),
    2: (-36.95, -1.379e+00, -2.551e+00, -4.31e+00, 5.293e+01, 0.0, 0.0, 0.0),
    3: (-11.04, -1.121e+00, -9.762e+00, -2.261e+00, 2.446e+02, 0.0, 0.0, 0.0),
    4: (1.544, -4.286e-01, -8.324e+00, 9.874e+00, 1.156e+02, -1.186e+02, 0.0, 0.0),
    5: (-25.62, 9.979e-02, -2.732e+00, 7.564e+01, -8.263e+02, 4.4e+03, -1.162e+04, 1.264e+04),
    6: (-3.943, -1.293e+00, 6.545e+00, -1.379e+01, 2.042e+01, 1.122e+02, -4.084e+02, 3.131e+02),
    7: (0.0, -1.6e+00, 2.889e+00, -1.195e+00, 8.953e-01, -1.774e+00, -2.413e+00, 3.475e+00),
    8: (-7.364, -1.251e+00, 3.134e+00, -6.197e+00, 8.038e+00, -6.68e+00, 3.234e+00, -7.514e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941772B2/embodiment-3")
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
