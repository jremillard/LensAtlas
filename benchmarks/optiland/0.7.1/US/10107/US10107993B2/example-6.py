"""US10107993B2/example-6: miniature camera lens, 5 elements, 0.7 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.7 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.4, 0.9, (1.883, 40.76)),  # 1
    (4.65, 4.0, None),
    (22.509, 1.53, (1.5255, 55.2)),
    (1.311, 1.73, None),
    (5.104, 2.54, (1.61441, 25.11)),  # 5
    (-4.255, 1.76, None),
    (INF, 0.14, None),  # 7: stop
    (3.151, 1.69, (1.5255, 55.2)),
    (-0.958, 0.1, None),
    (-1.272, 0.5, (1.61441, 25.11)),  # 10
    (-2.703, 0.4, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.5, None),
    (INF, 0.4, (1.54429, 69.85)),
    (INF, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.17385e-02, -1.84005e-03, 9.22521e-05, -1.60746e-06),
    4: (-0.854, 1.94426e-02, -1.02794e-02, 9.26569e-04, -3.88434e-05),
    5: (0.0, -1.63411e-03, 2.86964e-03, -2.76546e-04, 1.10422e-06),
    6: (0.0, 1.15753e-02, 4.42631e-04, -1.07688e-04, 1.92305e-06),
    8: (0.0, -1.8244e-02, -2.2523e-02, -3.65954e-03, -3.062e-02),
    9: (-0.711, 1.21196e-01, -1.0353e-01, 2.30865e-02, 7.89597e-04),
    10: (0.0, 4.36412e-02, -1.18056e-01, 9.29479e-03, 5.84465e-02),
    11: (0.732, -1.28579e-02, -2.29685e-02, 1.53332e-02, 2.95746e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107993B2/example-6")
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
