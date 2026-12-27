"""US10976522B2/table-16: camera lens, 6 elements, 10.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 10.5 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.67, 7.519, (1.55332, 71.7)),  # 1
    (5.65, 1.402, None),
    (50.839, 2.076, (1.82115, 24.1)),
    (13.311, 5.47, None),
    (INF, 0.1, None),  # 5: stop
    (5.673, 1.5, (1.55332, 71.7)),
    (481.627, 0.1, None),
    (14.979, 1.645, (1.55032, 75.5)),
    (-14.979, 0.7, (1.80518, 25.5)),
    (13.019, 0.1, None),  # 10
    (5.813, 2.954, (1.55332, 71.7)),
    (-5.749, 2.055, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.0, -4.68585e-05, 1.6373e-06, -1.16499e-06, 5.1715e-08, -9.99113e-10, 8.12299e-12, -9.59135e-15, -1.31691e-16),
    2: (-1.0, 9.11228e-04, -2.25029e-04, 7.07205e-06, 1.41834e-06, -1.0988e-07, 2.23537e-09, 0.0, 0.0),
    3: (-1.0, 8.27426e-03, -1.03965e-03, 7.7708e-05, -3.09459e-06, 5.00864e-08, 0.0, 0.0, 0.0),
    4: (-1.0, 1.00936e-02, -2.07292e-03, 2.02109e-04, -1.02253e-05, 2.10735e-07, 0.0, 0.0, 0.0),
    6: (0.0, -1.86732e-03, 8.29552e-04, 2.46472e-04, -5.28461e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 8.76462e-04, 8.31948e-04, 1.18117e-05, -9.06662e-05, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -2.17872e-03, -1.56166e-04, 1.14937e-04, -1.13989e-05, 3.56844e-07, 0.0, 0.0, 0.0),
    12: (0.0, -1.89998e-02, 5.03376e-03, -8.23333e-04, 7.83692e-05, -2.82353e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10976522B2/table-16")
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
