"""US8913155B2/example-1: miniature camera lens, 5 elements, 4.86 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.401, 0.52, (1.53463, 56.22)),
    (-10.74, 0.13, None),
    (7.578, 0.32, (1.61417, 25.64)),
    (1.958, 0.27, None),  # 5
    (4.224, 0.44, (1.53463, 56.22)),
    (34.692, 0.8, None),
    (-2.0, 0.63, (1.53463, 56.22)),
    (-1.086, 0.29, None),
    (7.512, 0.68, (1.53463, 56.22)),  # 10
    (1.396, 0.75, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.81, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.324, 1.66076e-03, -3.90365e-03, -9.33614e-04, -1.34428e-04, 0.0, 0.0),
    3: (-65.44, 6.88876e-03, 3.1592e-02, -4.49798e-02, 2.0371e-02, 0.0, 0.0),
    4: (-47.348, -3.33173e-02, 1.40676e-01, -1.35475e-01, 4.83422e-02, 0.0, 0.0),
    5: (-8.07, 1.08057e-02, 8.76319e-02, -8.03573e-02, 2.35495e-02, 0.0, 0.0),
    6: (-44.127, 9.06254e-03, -3.08109e-02, 3.92899e-02, -1.18424e-02, 0.0, 0.0),
    7: (0.784, -2.2901e-02, 6.12065e-03, -1.35306e-02, 7.78729e-03, 0.0, 0.0),
    8: (-0.303, -4.19019e-03, -6.58463e-04, 7.05634e-03, -3.77606e-03, -1.55491e-05, 0.0),
    9: (-1.559, 1.69598e-02, -2.21033e-02, 8.26692e-03, 1.83657e-03, -7.35257e-04, 0.0),
    10: (-438.512, -2.17832e-02, 1.20323e-03, 5.91454e-04, -8.67482e-05, 3.54084e-06, -1.20847e-08),
    11: (-7.775, -3.07518e-02, 5.44554e-03, -8.17781e-04, 6.80091e-05, -2.19957e-06, 1.27436e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8913155B2/example-1")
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
