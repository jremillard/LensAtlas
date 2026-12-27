"""US10564405B2/embodiment-1: camera lens, 7 elements, 1.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.716, 0.8, (1.835, 42.72)),  # 1
    (3.89, 1.66, None),
    (50.0, 0.6, (1.74, 59.1)),
    (2.7, 2.39, None),
    (-4.1, 1.6, (1.804, 46.5)),  # 5
    (-7.476, 0.29, None),
    (3.721, 1.27, (1.805, 40.9)),
    (-9.715, 0.76, None),
    (INF, 0.7, None),  # 9: stop
    (4.631, 0.95, (1.773, 49.62)),  # 10
    (-2.6, 0.3, (1.923, 20.88)),
    (3.875, 0.15, None),
    (3.919, 1.08, (1.74, 59.1)),
    (-5.307, 0.62, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.737195e-02, -1.990643e-03, 9.325857e-05, -1.579806e-06),
    4: (-1.0, 2.519815e-02, 5.374012e-03, -1.35876e-03, 6.76766e-05),
    7: (0.0, 5.240657e-04, -7.662172e-05, -1.92098e-05, 0.0),
    8: (0.0, 6.900172e-03, -9.121338e-04, 9.508714e-05, 0.0),
    13: (0.0, -1.14327e-02, 3.426939e-03, -3.52636e-04, 0.0),
    14: (0.0, 6.725823e-03, 1.116064e-03, 1.937055e-04, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10564405B2/embodiment-1")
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
