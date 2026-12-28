"""US8169719B2/embodiment-2: miniature camera lens, 3 elements, 5.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 5.2 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.931, 1.12, (1.583, 59.5)),  # 1
    (5.389, 0.3, None),
    (INF, 0.75, None),  # 3: stop
    (-1.375, 0.75, (1.821, 24.1)),
    (-1.88, 0.22, None),  # 5
    (4.17, 1.57, (1.53, 55.8)),
    (6.37, 1.23, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.6858, 1.391e-02, 8.98e-05, 2.696e-03, -7.952e-04, 0.0, 0.0, 0.0, 0.0),
    2: (18.4882, -1.557e-02, -1.068e-02, 7.844e-04, -4.827e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.6311, -3.887e-02, -6.302e-03, 5.866e-02, -2.294e-01, 2.953e-01, -1.378e-01, -3.743e-03, -1.281e-05),
    5: (0.4237, -2.418e-02, 3.98e-02, -1.249e-02, 4.833e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-48.0081, -1.175e-02, 4.749e-03, -5.716e-04, 2.676e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-32.1804, -1.473e-02, 5.95e-05, 9.708e-05, -1.029e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8169719B2/embodiment-2")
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
