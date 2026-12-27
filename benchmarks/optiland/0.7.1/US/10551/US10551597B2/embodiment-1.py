"""US10551597B2/embodiment-1: camera lens, 6 elements, 5.91 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.91 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.58, 0.945, (1.52, 65)),  # 1
    (3.39, 4.005, None),
    (-3.61, 1.88, (1.9, 35)),
    (-4.9, 0.1, None),
    (INF, 0.085, None),  # 5: stop
    (12.41, 1.646, (1.52, 80)),
    (-9.71, 1.082, None),
    (5.89, 2.453, (1.78, 50)),
    (10.46, 0.419, (1.94, 18)),
    (4.17, 0.734, None),  # 10
    (6.33, 2.832, (1.68, 54)),
    (-46.94, 3.368, None),
    (INF, 0.8, (1.52, 54.5)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.215, -4.01e-04, -2e-05, -1.22e-05, 2.982e-07),
    12: (-170.0, 1.892e-06, -1.04e-04, -2.94e-06, -2.23e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551597B2/embodiment-1")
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
