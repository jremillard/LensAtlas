"""US8964309B2/example-9: miniature camera lens, 5 elements, 3.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.19, None),  # 1: stop
    (2.265, 0.46, (1.53048, 55.71)),
    (-7.815, 0.15, None),
    (INF, 0.3, (1.63415, 23.96)),
    (2.313, 0.32, None),  # 5
    (2.565, 0.45, (1.53048, 55.71)),
    (10.768, 0.68, None),
    (-9.33, 0.55, (1.53048, 55.71)),
    (-1.075, 0.39, None),
    (-2.147, 0.3, (1.53048, 55.71)),  # 10
    (1.896, 0.55, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.067, 6.22689e-03, 1.00217e-02, -1.03713e-04, 7.13189e-04, 0.0, 0.0),
    3: (0.0, 2.57374e-02, 1.59908e-01, -2.11896e-01, 6.13119e-02, 0.0, 0.0),
    4: (0.0, -9.19699e-02, 3.27238e-01, -4.04625e-01, 1.02229e-01, 0.0, 0.0),
    5: (-19.272, -1.64795e-02, 1.46338e-01, -2.05354e-01, 7.45224e-02, -1.13963e-02, 0.0),
    6: (-29.871, 3.50064e-02, -1.26351e-01, 1.21703e-01, -3.60419e-02, 1.5336e-03, 0.0),
    7: (-15.448, -9.1017e-02, 2.80349e-02, -6.18284e-02, 4.1287e-02, -1.52245e-03, 0.0),
    8: (0.0, -4.24855e-02, 1.13239e-03, 1.8784e-02, -2.76789e-02, 7.7798e-03, 0.0),
    9: (-3.858, -9.69825e-02, 7.5796e-02, -2.10361e-02, 4.21519e-03, -5.15564e-04, 0.0),
    10: (-7.054, -7.41543e-02, 2.34448e-02, 3.61515e-04, -7.77666e-04, 9.00354e-05, -2.85599e-06),
    11: (-15.885, -7.03423e-02, 2.70188e-02, -8.65997e-03, 1.74296e-03, -2.06315e-04, 1.11274e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964309B2/example-9")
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
