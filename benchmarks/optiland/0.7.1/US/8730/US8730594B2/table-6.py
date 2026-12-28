"""US8730594B2/table-6: miniature camera lens, 4 elements, 3.24 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.24 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.6995, 0.723, (1.5346, 56.2)),  # 1: stop
    (-5.8708, 0.116, None),
    (-4.4436, 0.379, (1.6142, 25.6)),
    (8.2306, 0.45, None),
    (-2.1959, 0.559, (1.5441, 56)),  # 5
    (-0.6198, 0.03, None),
    (-100.0, 0.483, (1.5346, 56.2)),
    (0.7354, 0.7, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.413256582, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.791, 2.221e-02, -1.026e-01, 1.933e-01, -4.347e-01, 0.0, 0.0, 0.0),
    2: (0.0, -2.926e-01, -1.544e-01, 3.067e-01, -2.089e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.325e-01, -1.554e-01, 5.505e-01, -1.37e-01, 0.0, 0.0, 0.0),
    4: (-29.55, -6.048e-02, -9.395e-04, 9.007e-02, -1.423e-01, 8.051e-02, 0.0, 0.0),
    5: (0.71, 6.936e-02, -4.231e-01, 2.236e+00, -6.091e+00, 8.765e+00, -6.571e+00, 1.974e+00),
    6: (-3.837, -3.15e-01, 5.549e-01, -5.49e-01, 3.037e-01, -6.809e-03, -6.093e-02, 2.144e-02),
    7: (0.0, -7.214e-02, 3.64e-03, 5.307e-03, 0.0, 0.0, 0.0, 0.0),
    8: (-7.114, -1.468e-01, 1.121e-01, -7.492e-02, 3.249e-02, -8.854e-03, 1.352e-03, -8.878e-05),
    10: (0.3067, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-6")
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
