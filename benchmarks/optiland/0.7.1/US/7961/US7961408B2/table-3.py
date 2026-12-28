"""US7961408B2/table-3: wide-angle lens, 5 elements, 2.278 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.278 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.571, 0.5, (1.543, 55.5)),  # 1
    (1.861, 0.717, None),
    (9.888, 1.741, (1.607, 27)),
    (3.463, 0.177, None),
    (6.38, 1.954, (1.744, 44.9)),  # 5: stop
    (-2.663, 0.196, None),
    (4.453, 2.37, (1.696, 55.4)),
    (-2.4, 0.7, (1.846, 23.8)),
    (-498.956, 0.84, None),
    (INF, 0.3, (1.517, 64.1)),  # 10
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (330.27761, 6.34e-03, -3.4e-04),
    2: (0.71282, -5.19e-03, 0.0),
    3: (-181.15144, -7.71e-03, -6.06e-03),
    4: (4.10321, -2.015e-02, -1.99e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7961408B2/table-3")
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
