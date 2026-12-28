"""US10488635B2/example-3: wide-angle lens, 4 elements, 0.63 mm, f/2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -1.426
STOP = 5
EPD = 0.63 / 2.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.9, 0.3, (1.883, 40.76)),  # 1
    (1.805, 1.33, None),
    (2.059, 2.06, (1.61441, 25.11)),
    (15.195, 0.51, None),
    (INF, 0.1, None),  # 5: stop
    (0.894, 0.3, (1.68948, 31.02)),
    (0.65, 0.8, (1.59201, 67.02)),
    (-0.675, 0.05, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.23, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.56977e-02, -2.42074e-02, -1.25273e-03),
    4: (0.0, -1.6089e-01, 6.00386e-02, 0.0),
    6: (0.0, -1.76167e-01, 7.56171e-02, 0.0),
    8: (0.0, 2.0145e+00, -7.30124e+00, 1.5149e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10488635B2/example-3")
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
