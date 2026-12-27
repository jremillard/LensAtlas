"""US8861099B2/example-3: miniature camera lens, 6 elements, 3.59 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.59 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.684, 0.431, (1.5346, 56.2)),  # 1: stop
    (12.374, 0.03, None),
    (3.75, 0.27, (1.6355, 23.9)),
    (1.603, 0.268, None),
    (32.956, 0.385, (1.5438, 55.8)),  # 5
    (-3.418, 0.486, None),
    (-2.285, 0.758, (1.5438, 55.8)),
    (-0.929, 0.026, None),
    (-2.055, 0.278, (1.6355, 23.9)),
    (-2.587, 0.055, None),  # 10
    (3.888, 0.526, (1.5346, 56.2)),
    (1.071, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.715, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4846, 3.116e-02, 4.185e-03, -1.529e-02, 4.07e-02),
    2: (0.0, -2.047e-03, 7.998e-02, -1.036e-02, -1.64e-02),
    3: (-17.46, -5.647e-02, 1.065e-01, -2.79e-02, -4.948e-02),
    4: (1.24, -1.414e-01, 3.893e-02, 2.92e-02, -7.696e-02),
    5: (0.0, -5.042e-02, -2.374e-02, -7.017e-03, 7.221e-02),
    6: (1.839, -1.899e-02, 1.695e-02, -6.35e-02, 6.563e-02),
    7: (-2.511, -4.25e-03, 3.164e-03, 5.737e-03, -1.593e-04),
    8: (-1.122, 1.245e-01, -9.095e-02, 4.839e-02, -9.139e-03),
    9: (0.3437, -1.093e-02, 2.49e-02, -1.671e-03, 3.762e-04),
    10: (0.01564, -4.726e-03, 1.804e-03, 4.641e-04, 2.964e-04),
    11: (-491.6, -3.864e-02, 5.309e-03, 2.892e-04, -1.734e-05),
    12: (-9.61, -3.68e-02, 8.626e-03, -1.122e-03, 5.909e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861099B2/example-3")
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
