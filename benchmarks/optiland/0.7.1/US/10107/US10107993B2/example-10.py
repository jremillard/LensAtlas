"""US10107993B2/example-10: miniature camera lens, 5 elements, 0.7 mm, f/2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.7 / 2.74

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.0, 0.9, (1.883, 40.76)),  # 1
    (5.663, 4.31, None),
    (28.394, 1.53, (1.5255, 55.2)),
    (1.309, 1.97, None),
    (6.083, 2.16, (1.61441, 25.11)),  # 5
    (-4.289, 1.69, None),
    (INF, 0.11, None),  # 7: stop
    (3.488, 1.62, (1.5255, 55.2)),
    (-0.813, 0.1, None),
    (-1.119, 0.5, (1.61441, 25.11)),  # 10
    (-2.77, 0.4, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.5, None),
    (INF, 0.4, (1.54429, 69.85)),
    (INF, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.19909e-02, -1.83652e-03, 9.20249e-05, -1.6163e-06),
    4: (-0.854, 1.75517e-02, -1.03019e-02, 9.26201e-04, -3.90454e-05),
    5: (0.0, -4.63397e-04, 2.90018e-03, -2.92313e-04, -3.23995e-07),
    6: (0.0, 1.31252e-02, 4.55045e-04, -1.11808e-04, 1.63501e-06),
    8: (0.0, -3.87854e-02, -2.21237e-02, -1.12268e-04, -1.62412e-01),
    9: (-0.719, 1.42583e-01, -1.15221e-01, 4.87687e-02, -3.81795e-02),
    10: (0.0, 2.21906e-02, -1.06222e-01, 7.86827e-03, 4.72639e-02),
    11: (2.57, -1.6193e-02, -2.8323e-02, 2.19284e-02, 8.254e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107993B2/example-10")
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
