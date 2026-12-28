"""US2346062A/example-1: camera lens, 4 elements, 100 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 100 / 8

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.7, 11.1, (1.744, 45.8)),  # 1
    (INF, 7.4, (1.649, 33.8)),
    (101.2, 13.8, None),
    (INF, 14.0, None),  # 4: stop
    (-101.2, 7.4, (1.649, 33.8)),  # 5
    (INF, 11.1, (1.744, 45.8)),
    (-62.7, 68.7712, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2346062A/example-1")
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
