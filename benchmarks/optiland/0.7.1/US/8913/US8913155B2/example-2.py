"""US8913155B2/example-2: miniature camera lens, 5 elements, 4.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.21, None),  # 1: stop
    (2.459, 0.55, (1.53463, 56.22)),
    (-21.614, 0.16, None),
    (7.699, 0.33, (1.61417, 25.64)),
    (2.078, 0.27, None),  # 5
    (3.677, 0.45, (1.53463, 56.22)),
    (14.105, 0.76, None),
    (-2.745, 0.74, (1.53463, 56.22)),
    (-1.171, 0.48, None),
    (4.656, 0.4, (1.53463, 56.22)),  # 10
    (1.204, 0.75, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.044, 2.4931e-03, 1.72515e-03, -3.13537e-03, 0.0, 0.0),
    3: (-3.793, -1.49471e-02, 5.54994e-02, -5.83938e-02, 1.92555e-02, 0.0),
    4: (-152.889, -5.55246e-02, 1.35201e-01, -1.23385e-01, 3.9567e-02, 0.0),
    5: (-10.082, -5.81291e-03, 7.85361e-02, -6.52767e-02, 1.71395e-02, 0.0),
    6: (-33.196, 2.02435e-02, -3.57377e-02, 2.70758e-02, -5.41416e-03, 0.0),
    7: (-417.653, 1.01548e-03, -7.17533e-03, -8.13242e-03, 5.39293e-03, 0.0),
    8: (0.009, -4.05578e-03, 1.33966e-02, -4.8023e-03, -1.86127e-04, -9.88582e-05),
    9: (-2.381, -1.27976e-02, -6.20545e-03, 7.77262e-03, -1.28568e-03, -1.02634e-05),
    10: (-169.578, -2.39409e-02, 2.87488e-03, 5.87744e-05, -2.50853e-05, 1.03377e-06),
    11: (-6.968, -2.91346e-02, 5.01845e-03, -6.85431e-04, 5.11495e-05, -1.52851e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8913155B2/example-2")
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
