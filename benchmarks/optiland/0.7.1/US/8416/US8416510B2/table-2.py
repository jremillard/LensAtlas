"""US8416510B2/table-2: wide-angle lens, 5 elements, 1.815 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 1.815 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.614, 0.6, (1.835, 43)),  # 1
    (2.35, 2.3, None),
    (-11.081, 4.0, (1.56116, 56)),
    (-3.897, 0.2, None),
    (INF, 0.3, None),  # 5: stop
    (4.285, 1.0, (1.53116, 56)),
    (-8.991, 0.1, None),
    (10.117, 1.8, (1.618, 63.4)),
    (-1.796, 0.6, (1.80518, 25.5)),
    (-7.763, 0.7, None),  # 10
    (INF, 0.7, (1.51633, 64.1)),
    (INF, 1.2885, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -1.360019e-02, -2.089661e-04),
    4: (-6.959594, -7.918968e-03, 1.356892e-03),
    6: (0.0, 1.507522e-02, -1.598968e-03),
    7: (-14.48742, 4.214448e-03, -2.560995e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8416510B2/table-2")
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
