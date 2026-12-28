"""US12054104B2/embodiment-1: wide-angle lens, 6 elements, 3.462 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.462 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.888, 1.2, (1.569, 56)),  # 1
    (3.611, 2.61, None),
    (1243.35, 0.8, (1.497, 81.6)),
    (4.165, 0.64, None),
    (7.122, 3.16, (2.001, 25.4)),  # 5
    (-21.368, 0.15, None),
    (INF, 0.67, None),  # 7: stop
    (-7.175, 0.65, (1.847, 23.8)),
    (5.476, 2.55, (1.755, 52.3)),
    (-5.666, 0.1, None),  # 10
    (6.776, 3.37, (1.497, 81.6)),
    (-8.612, 0.3, None),
    (INF, 0.4, (1.517, 64.21)),
    (INF, 4.285, None),
    (INF, 0.4, (1.517, 64.21)),  # 15
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-0.332, -5.556e-04, 7.015e-05, -3.241e-06, 1.517e-07, 1.054e-10),
    12: (-1.325, 1.05e-03, -6.86e-05, 1.659e-05, -1.224e-06, 4.111e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12054104B2/embodiment-1")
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
