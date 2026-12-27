"""US9323027B2/embodiment-1: miniature camera lens, 5 elements, 1.533 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.533 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.429, 0.6, (1.713, 53.94)),  # 1
    (2.4909, 2.2365, None),
    (-4.5243, 2.1268, (1.636, 23.89)),
    (-2.9305, 0.3965, None),
    (INF, 0.2378, None),  # 5: stop
    (-2.8493, 1.9411, (1.532, 55.86)),
    (-2.6229, 0.1, None),
    (2.5204, 1.8121, (1.532, 55.86)),
    (-1.6702, 0.0963, None),
    (-1.4894, 0.3539, (1.636, 23.89)),  # 10
    (-6.6708, 1.0, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.7134, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4e-03, 3e-04, -1e-04, 0.0),
    4: (0.0, 2.45e-02, -3.9e-03, 6e-04, 0.0),
    6: (9.1722, 4.82e-02, 1.33e-01, -3.702e-01, 4.559e-01),
    7: (0.4914, -5.1e-03, -8.2e-03, 2.5e-03, -4e-04),
    8: (-1.2329, -6e-04, 9e-04, -7e-04, -7e-04),
    9: (-0.1776, 1.29e-02, 2.7e-03, 1.3e-03, 3e-04),
    10: (-0.3307, 1.06e-02, 1e-02, 2.3e-03, 7e-04),
    11: (0.0, 1.88e-02, 3.3e-03, 1.3e-03, -2e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323027B2/embodiment-1")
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
