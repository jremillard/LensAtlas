"""US8730594B2/table-12: miniature camera lens, 4 elements, 3.51 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.51 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.162, None),  # 1: stop
    (1.4359, 0.664, (1.5346, 56.2)),
    (50.9998, 0.085, None),
    (-7.9002, 0.317, (1.6355, 23.9)),
    (11.0299, 0.497, None),  # 5
    (-2.6488, 0.749, (1.5441, 56)),
    (-0.7212, 0.212, None),
    (-2.0461, 0.341, (1.5346, 56.2)),
    (1.2353, 0.485, None),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.54697273, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.079, 1.951e-02, 1.089e-02, 1.176e-02, -1.615e-01, 0.0, 0.0, 0.0),
    3: (-97.0, -1.662e-01, -2.397e-01, 3.418e-01, -1.517e-01, 0.0, 0.0, 0.0),
    4: (-26.19, -9.826e-02, -1.872e-01, 3.005e-01, 2.687e-01, -2.657e-01, 0.0, 0.0),
    5: (0.3248, 1.144e-01, -8.212e-02, 2.459e-01, -1.522e-01, 9.541e-02, 3.205e-02, 0.0),
    6: (-1.66, -4.829e-02, 1.162e-02, 3.507e-01, -9.959e-01, 8.245e-01, -3.222e-02, -2.362e-01),
    7: (-3.66123, -1.604e-01, 2.281e-01, -1.421e-01, 3.722e-02, 3.641e-03, -7.821e-03, 2.056e-03),
    8: (-38.25, -3.459e-02, 7.723e-03, -1.414e-04, -5.914e-05, 0.0, 0.0, 0.0),
    9: (-10.199, -8.064e-02, 3.968e-02, -1.711e-02, 4.791e-03, -8.654e-04, 8.924e-05, -4.009e-06),
    11: (0.3418, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-12")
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
