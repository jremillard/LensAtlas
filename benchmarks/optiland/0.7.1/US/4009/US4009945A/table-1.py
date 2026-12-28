"""US4009945A/table-1: microscope objective, 9 elements, 3.107 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 3.107 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (23.79, 3.5, (1.53604, 51.4)),  # 1: stop
    (-8.024, 1.0, (1.59167, 52.9)),
    (INF, 7.3, None),
    (-80.49, 1.0, (1.51, 60.9)),
    (11.077, 16.0, None),  # 5
    (13.164, 3.2, (1.48772, 81.6)),
    (-5.54, 1.0, (1.61771, 50.8)),
    (-64.735, 2.1, None),
    (6.3, 4.15, (1.48772, 81.6)),
    (-5.95, 1.0, (1.67764, 32)),  # 10
    (319.38, 0.4, None),
    (3.701, 1.92, (1.48772, 81.6)),
    (14.79, 0.1, None),
    (1.885, 2.26, (1.694, 54.6)),
    (1.14, 0.3337, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4009945A/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
