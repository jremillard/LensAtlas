"""US10107993B2/example-4: wide-angle lens, 5 elements, 0.66 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.66 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.954, 0.9, (1.95375, 32.32)),  # 1
    (3.918, 3.5, None),
    (40.928, 1.85, (1.5255, 55.2)),
    (1.425, 1.55, None),
    (5.713, 2.38, (1.61441, 25.11)),  # 5
    (-4.529, 2.36, None),
    (INF, 0.2, None),  # 7: stop
    (3.045, 1.77, (1.5255, 55.2)),
    (-0.98, 0.2, None),
    (-1.619, 0.9, (1.61441, 25.11)),  # 10
    (-5.056, 0.7, None),
    (INF, 0.4, (1.54429, 69.85)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.36409e-02, -2.04312e-03, 1.14184e-04, -2.4e-06),
    4: (-0.797, 9.92391e-03, -8.90064e-03, 1.1138e-03, -6.56583e-05),
    5: (0.0, 6.66084e-03, 9.36028e-04, -1.01318e-04, 0.0),
    6: (0.0, 1.23106e-02, -7.37941e-04, 2.55699e-05, 0.0),
    8: (0.0, -5.55503e-02, -7.88071e-03, -4.02901e-02, 0.0),
    9: (-0.623, 9.79481e-02, -1.29617e-02, -7.49687e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107993B2/example-4")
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
