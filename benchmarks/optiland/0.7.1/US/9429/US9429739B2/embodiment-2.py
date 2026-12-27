"""US9429739B2/embodiment-2: camera lens, 6 elements, 2.036 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.036 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.339, 2.2, (1.7725, 51.6)),  # 1: stop
    (3.2, 3.191, None),
    (74.576, 0.8, (1.535, 54.71)),
    (2.597, 1.16, None),
    (9.622, 2.0, (1.6142, 29.58)),  # 5
    (-6.159, 1.489, None),
    (INF, 1.1, None),
    (INF, 1.09, None),
    (41.09, 1.345, (1.5913, 63.14)),
    (-4.32, 0.1, None),  # 10
    (9.71, 0.55, (1.9429, 17.9)),
    (4.583, 3.76, (1.4388, 90.95)),
    (-5.664, 2.1, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 1.285, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.482909622, -2.60575e-03, -7.4802228e-04, 1.7268449e-05, -4.4051336e-06),
    5: (-1.0, -2.676009e-04, -4.1678164e-04, 7.1327382e-05, -4.81105e-06),
    9: (-1.0, -5.077612e-03, 1.2955517e-03, -4.4681899e-04, 5.8194312e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9429739B2/embodiment-2")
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
