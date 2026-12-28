"""US4214816A/embodiment-1: telephoto lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.68, 5.2, (1.6073, 59.5)),  # 1
    (453.8, 0.23, None),
    (33.59, 5.2, (1.67, 57.1)),
    (79.52, 1.7, None),
    (188.42, 4.3, (1.6727, 32.2)),  # 5
    (103, 2.8, None),
    (113.9, 5.5, (1.7552, 27.5)),
    (20.18, 6.522, None),
    (INF, 17.778, None),  # 9: stop
    (65.15, 1.8, (1.8052, 25.4)),  # 10
    (211.9, 41.2474, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4214816A/embodiment-1")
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
