"""US8861099B2/example-2: miniature camera lens, 6 elements, 4.2 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.678, 0.453, (1.5346, 56.2)),  # 1: stop
    (15.19, 0.036, None),
    (3.693, 0.361, (1.6355, 23.9)),
    (1.585, 0.325, None),
    (212.104, 0.317, (1.5438, 55.8)),  # 5
    (-3.973, 0.53, None),
    (-2.088, 0.63, (1.5438, 55.8)),
    (-0.941, 0.03, None),
    (-2.086, 0.295, (1.6355, 23.9)),
    (-2.654, 0.062, None),  # 10
    (4.257, 0.506, (1.5346, 56.2)),
    (1.097, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4341, 2.636e-02, 3.346e-02, -5.451e-02, 5.353e-02),
    2: (0.0, -3.75e-03, 7.392e-02, -1.196e-02, -1.803e-02),
    3: (-16.02, -6.074e-02, 1.095e-01, -2.518e-02, -4.92e-02),
    4: (1.269, -1.38e-01, 3.979e-02, 3.077e-02, -7.969e-02),
    5: (0.0, -4.841e-02, -2.391e-02, -7.584e-03, 7.198e-02),
    6: (2.362, -2.634e-02, 1.985e-02, -5.71e-02, 6.707e-02),
    7: (-2.318, -4.166e-03, 2.785e-03, 5.737e-03, -1.015e-04),
    8: (-1.141, 1.305e-01, -8.927e-02, 4.83e-02, -9.394e-03),
    9: (0.3883, -1.031e-02, 2.401e-02, -1.775e-03, 3.107e-04),
    10: (0.06565, -6.384e-03, 1.213e-03, 3.863e-04, 2.589e-04),
    11: (-403.1, -3.95e-02, 5.345e-03, 2.809e-04, -2.179e-05),
    12: (-8.583, -4.045e-02, 8.872e-03, -1.129e-03, 5.618e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861099B2/example-2")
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
