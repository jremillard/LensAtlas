"""US8411374B2/example-3: miniature camera lens, 5 elements, 4.84 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.34, None),  # 1: stop
    (2.468, 0.78, (1.53368, 55.9)),
    (-8.207, 0.16, None),
    (14.479, 0.32, (1.6142, 25.59)),
    (2.049, 0.43, None),  # 5
    (5.723, 0.78, (1.53368, 55.9)),
    (-10.799, 0.44, None),
    (-2.625, 0.83, (1.53368, 55.9)),
    (-1.206, 0.68, None),
    (-6.231, 0.43, (1.53368, 55.9)),  # 10
    (2.11, 0.58, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.606, 1.16998e-02, -1.46368e-03, 3.8612e-03, 0.0, 0.0),
    3: (-277.062, 2.12171e-02, -4.10754e-03, 4.17051e-03, 0.0, 0.0),
    4: (25.139, -9.38778e-03, -2.43793e-04, -1.04062e-03, -1.11891e-03, 0.0),
    5: (0.292, -9.01873e-02, 5.45676e-02, -2.55743e-02, 3.9776e-03, 0.0),
    6: (0.0, -3.3734e-02, -2.73158e-03, 5.25322e-03, -5.22112e-04, 0.0),
    7: (0.0, -3.29523e-02, 1.57911e-02, -1.04174e-02, 2.3375e-03, 0.0),
    8: (0.792, -3.07059e-02, 4.56142e-02, -1.24436e-02, 2.25572e-03, -1.58094e-04),
    9: (-1.324, 2.65702e-02, -1.34232e-02, 6.59309e-03, -1.38976e-04, -1.37537e-04),
    10: (4.805, 1.1747e-02, -9.9636e-03, 1.36952e-03, 6.54083e-05, -1.29532e-05),
    11: (-8.831, -2.31969e-02, 2.64634e-03, -5.61449e-04, 7.28908e-05, -3.62569e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8411374B2/example-3")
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
