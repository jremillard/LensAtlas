"""US3848972A/embodiment-1: camera lens, 6 elements, 84.992 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 84.992 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.415, 6.24, (1.651, 56.15)),  # 1
    (382.376, 0.15, None),
    (29.457, 1.8, (1.60311, 60.7)),
    (19.612, 8.87, (1.691, 54.84)),
    (53.405, 3.6, None),  # 5
    (119.915, 1.4, (1.80518, 25.43)),
    (18.538, 7.5, None),
    (INF, 10.0, None),  # 8: stop
    (125.044, 7.6, (1.697, 48.51)),
    (-17.176, 0.9, (1.62299, 58.14)),  # 10
    (-122.866, 42.3274, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3848972A/embodiment-1")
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
