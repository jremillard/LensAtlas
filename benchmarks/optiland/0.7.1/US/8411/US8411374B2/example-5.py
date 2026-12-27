"""US8411374B2/example-5: miniature camera lens, 5 elements, 4.24 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.36, None),  # 1: stop
    (1.814, 0.69, (1.53368, 55.9)),
    (-9.246, 0.05, None),
    (6.139, 0.34, (1.6142, 25.59)),
    (1.643, 0.45, None),  # 5
    (14.601, 0.52, (1.53368, 55.9)),
    (-4.505, 0.26, None),
    (-1.498, 0.61, (1.53368, 55.9)),
    (-1.027, 0.42, None),
    (12.18, 0.45, (1.53368, 55.9)),  # 10
    (1.488, 0.46, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.603, 1.92984e-02, -2.20073e-03, 8.5745e-03, 0.0, 0.0),
    3: (-507.451, -9.62241e-03, 5.3884e-02, -2.94817e-02, 0.0, 0.0),
    4: (-51.117, -4.13389e-02, 7.14397e-02, -4.29244e-02, -3.84809e-03, 0.0),
    5: (-0.346, -1.19863e-01, 1.38921e-01, -8.27229e-02, 2.36909e-02, 0.0),
    6: (-535.957, -2.51071e-02, -2.95193e-02, 1.21599e-02, 8.81144e-03, 0.0),
    7: (-14.791, -6.30609e-02, 5.7098e-02, -4.46778e-02, 1.64181e-02, 0.0),
    8: (-0.207, 1.87684e-02, 1.11253e-01, -4.98797e-02, 1.2331e-02, -1.16581e-03),
    9: (-1.825, 9.02884e-03, -1.05024e-02, 1.85446e-02, -3.78854e-03, -9.42612e-05),
    10: (-949.972, -5.43092e-02, 1.16749e-03, 8.41177e-04, 2.60846e-04, -4.79714e-05),
    11: (-8.476, -5.61138e-02, 1.25647e-02, -3.12325e-03, 4.29571e-04, -2.63925e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8411374B2/example-5")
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
