"""US3514185A/table-1: microscope objective, 9 elements, 8.142 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.142 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.4213, 2.89, (1.79631, 40.9)),  # 1: stop
    (-33.6828, 1.47, None),
    (-12.2654, 1.3, (1.7495, 35)),
    (8.1872, 2.9, None),
    (-8.9307, 2.42, (1.80518, 25.5)),  # 5
    (35.9346, 0.41, None),
    (-86.5722, 1.99, (1.713, 53.9)),
    (-10.65, 0.05, None),
    (21.8695, 1.29, (1.80518, 25.5)),
    (10.4, 2.76, (1.79668, 45.3)),  # 10
    (-25.7478, 0.64, None),
    (13.5484, 3.5, (1.713, 53.9)),
    (-464.2827, 0.69, None),
    (8.6654, 2.17, (1.43386, 94.9)),
    (-11.0132, 1.15, (1.44628, 67.2)),  # 15
    (46.9514, 4.6078, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3514185A/table-1")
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
