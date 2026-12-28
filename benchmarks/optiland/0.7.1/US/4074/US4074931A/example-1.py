"""US4074931A/example-1: zoom lens, 7 elements, 36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.498, 1.98, (1.816, 46.8)),  # 1
    (28.292, 10.19, None),
    (-115.896, 1.4, (1.6968, 56.5)),
    (77.925, 3.3, None),
    (54.58, 5.01, (1.77551, 37.8)),  # 5
    (-1879.35, 45.989, None),
    (54.2, 4.99, (1.6968, 56.5)),
    (-159.222, 1.0, None),
    (INF, 1.0, None),  # 9: stop
    (35.335, 6.49, (1.816, 46.8)),  # 10
    (81.154, 2.6, None),
    (-131.435, 13.24, (1.80518, 25.4)),
    (26.491, 4.19, None),
    (99.329, 3.8, (1.757, 47.9)),
    (-48.129, 44.8451, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4074931A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
