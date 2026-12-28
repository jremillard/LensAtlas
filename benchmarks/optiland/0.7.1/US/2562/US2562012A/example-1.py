"""US2562012A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (46, 4.3, (1.6127, 54.9)),  # 1
    (110, 0.21, None),
    (29.3, 11.0, (1.653, 46.2)),
    (-92.17, 2.36, (1.741, 34.5)),
    (21.675, 5.348, None),  # 5
    (INF, 1.602, None),  # 6: stop
    (-90, 7.0, (1.5012, 56.6)),
    (39.5, 10.0, (1.6913, 54.9)),
    (-69.98, 68.3497, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2562012A/example-1")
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
