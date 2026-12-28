"""US2792749A/example-1: camera lens, 6 elements, 94 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 94 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.6, 12.0, (1.691, 54.8)),  # 1
    (INF, 2.83, (1.6676, 41.9)),
    (44, 0.02, None),
    (19.39, 1.5, (1.7847, 25.7)),
    (15.2, 8.1, None),  # 5
    (INF, 8.1, None),  # 6: stop
    (-15.2, 1.5, (1.7847, 25.7)),
    (-19.39, 0.02, None),
    (-54.8, 2.83, (1.6676, 41.9)),
    (INF, 12.0, (1.691, 54.8)),  # 10
    (-28.4, 64.4496, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2792749A/example-1")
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
