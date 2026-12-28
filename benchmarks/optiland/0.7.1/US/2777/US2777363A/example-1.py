"""US2777363A/example-1: camera lens, 5 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.672, 12.737, (1.61995, 60.5)),  # 1
    (324.885, 0.291, None),
    (46.086, 18.633, (1.6045, 60.5)),
    (29.135, 12.82, None),
    (INF, 7.996, None),  # 5: stop
    (-46.304, 4.075, (1.6722, 32.2)),
    (46.304, 32.097, (1.6642, 56.2)),
    (-64.668, 0.727, None),
    (98.579, 22.854, (1.61995, 60.5)),
    (-139.126, 64.3359, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2777363A/example-1")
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
