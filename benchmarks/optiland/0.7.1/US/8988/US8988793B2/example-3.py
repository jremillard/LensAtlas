"""US8988793B2/example-3: miniature camera lens, 5 elements, 5.905 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.905 / 3.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.715, 0.82, (1.5346, 56)),  # 1: stop
    (-9.433, 0.058, None),
    (8.995, 0.448, (1.6142, 26)),
    (1.512, 0.345, None),
    (4.101, 0.77, (1.5346, 56)),  # 5
    (5.06, 0.557, None),
    (-5.909, 0.453, (1.6142, 26)),
    (-6.261, 0.171, None),
    (2.133, 0.696, (1.5346, 56)),
    (1.822, 0.235, None),  # 10
    (INF, 0.3, (1.5163, 64.12)),
    (INF, 1.248, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.748e-03, -6.028e-03, 3.41e-02, -2.208e-02, 0.0, 0.0, 0.0),
    2: (0.0, 9.597e-02, 1.868e-01, -4.09e-01, 2.008e-01, 0.0, 0.0, 0.0),
    3: (0.0, 1.786e-02, 3.03e-01, -5.887e-01, 2.732e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.254e-01, 3.624e-01, -4.699e-01, 2.04e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.074e-01, 1.674e-01, -8.02e-02, 1.429e-02, 0.0, 0.0, 0.0),
    6: (0.0, -9.229e-02, 1.3e-01, -2.237e-01, 2.431e-01, -1.248e-01, 2.626e-02, -2.083e-04),
    7: (0.0, 1.722e-01, -2.438e-01, 1.486e-01, -5.376e-02, -8.934e-03, 1.232e-02, -1.89e-03),
    8: (0.0, -1.534e-02, 3.45e-02, -4.167e-02, 1.454e-02, -3.636e-03, 1.329e-03, -2.025e-04),
    9: (-15.41, -3.113e-01, 1.666e-01, -4.358e-02, 1.88e-03, 8.446e-04, 1.385e-04, -4.609e-05),
    10: (-13.53, -1.766e-01, 8.321e-02, -3.23e-02, 9.143e-03, -1.783e-03, 2.034e-04, -1.12e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8988793B2/example-3")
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
