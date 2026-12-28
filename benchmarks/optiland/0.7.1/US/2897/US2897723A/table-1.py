"""US2897723A/table-1: camera lens, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.66834, 0.01, (1.74796, 44.9)),  # 1
    (1.5399, 0.001, None),
    (0.39242, 0.16, (1.69368, 55.1)),
    (-3.5481, 0.0237, (1.65533, 38.6)),
    (0.2476, 0.132, None),  # 5
    (INF, 0.13, None),  # 6: stop
    (-0.33982, 0.02, (1.76167, 27.8)),
    (1, 0.118, (1.70594, 41.2)),
    (-0.45973, 0.009, None),
    (1.5399, 0.22, (1.74796, 44.9)),  # 10
    (-0.81752, 0.6176, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2897723A/table-1")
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
