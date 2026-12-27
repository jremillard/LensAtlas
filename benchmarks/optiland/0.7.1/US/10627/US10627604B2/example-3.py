"""US10627604B2/example-3: wide-angle lens, 5 elements, 2.5 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.5 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.495, 0.4, (1.5348, 55.7)),  # 1
    (2.015, 1.264, None),
    (3.309, 0.4, (1.5348, 55.7)),
    (2.985, 1.786, None),
    (-3.253, 2.484, (1.5348, 55.7)),  # 5
    (-3.334, 0.845, None),  # 6: stop
    (INF, 0.797, None),
    (2.988, 1.877, (1.5348, 55.7)),
    (-1.871, 0.101, None),
    (-2.263, 0.296, (1.6503, 21.5)),  # 10
    (-18.074, 0.577, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 3.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.25, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.7692, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.586, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.8066, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 9.108e-03, -1.602e-03, 4.841e-04, -4.204e-05, 0.0, 0.0, 0.0),
    6: (1.334, 1.235e-02, 3.296e-03, -9.036e-04, 1.823e-04, 0.0, 0.0, 0.0),
    8: (0.0, 7.106e-03, 6.463e-03, -6.224e-03, 1.944e-03, -1.614e-04, -6.43e-05, 1.089e-05),
    9: (-5.737, -6.939e-02, 4.816e-02, -2.305e-02, 6.835e-03, -1.092e-03, 5.902e-05, 2.279e-06),
    10: (0.0, -2.728e-02, 4.023e-02, -1.029e-02, -7.924e-04, 1.496e-03, -3.754e-04, 3.206e-05),
    11: (0.0, -3.015e-02, 3.905e-02, -1.265e-02, 2.561e-03, 3.141e-05, -5.638e-05, 8.108e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10627604B2/example-3")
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
