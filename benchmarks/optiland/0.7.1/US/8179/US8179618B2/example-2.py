"""US8179618B2/example-2: miniature camera lens, 5 elements, 3.69 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.69 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.806, 0.6, (1.531, 56)),  # 1: stop
    (-23.094, 0.1, None),
    (3.288, 0.666, (1.531, 56)),
    (20.835, 0.783, None),
    (-1.292, 0.6, (1.632, 23)),  # 5
    (-2.278, 0.1, None),
    (3.353, 2.227, (1.531, 56)),
    (-1.19, 0.68, None),
    (-1.102, 0.6, (1.632, 23)),
    (-1100.0, 0.2, None),  # 10
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.611, 0.0, 0.0, 0.0, 0.0),
    2: (-10.0, -5.94e-03, 1.26e-02, -6.41e-03, 1.07e-03),
    3: (-2.697, -1.53e-04, 1.35e-02, -1.44e-03, -6.06e-03),
    4: (10.0, -1.55e-02, -4e-03, -2.34e-03, -1.24e-02),
    5: (-1.625, 4.54e-02, -5.03e-02, -1.68e-02, -1.14e-02),
    6: (-4.194, 3.87e-02, 3.74e-03, -1.55e-02, 3.13e-03),
    7: (-6.588, -3.81e-04, 5.57e-04, -1.69e-04, 1.96e-05),
    8: (-2.269, -2e-02, 1.49e-03, 3.83e-04, -3.02e-05),
    9: (-3.713, 3.53e-02, -2.57e-02, 6.56e-03, -6.54e-04),
    10: (-10.0, 4.39e-02, -1.9e-02, 3.44e-03, -2.55e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8179618B2/example-2")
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
