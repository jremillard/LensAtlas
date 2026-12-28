"""US3838911A/embodiment-1: telephoto lens, 5 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.297, 4.4, (1.62041, 60.2)),  # 1
    (355.454, 4.43, None),
    (29.103, 5.19, (1.48749, 69.8)),
    (INF, 1.77, (1.76182, 26.5)),
    (74.89, 12.25, None),  # 5
    (INF, 2.66, None),  # 6: stop
    (79.258, 1.79, (1.66998, 39.3)),
    (17.67, 14.7, None),
    (33.946, 2.52, (1.80518, 25.4)),
    (62.394, 37.4094, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3838911A/embodiment-1")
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
