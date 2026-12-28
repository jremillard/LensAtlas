"""US2810322A/example-1: camera lens, 4 elements, 1 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 5.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.1889, 0.06634, (1.523, 59.6)),  # 1
    (-0.4733, 0.00203, None),
    (-0.468, 0.01156, (1.64769, 33.9)),
    (0.6255, 0.1421, None),
    (INF, 0.07996, None),  # 5: stop
    (-0.1103, 0.01051, (1.523, 59.6)),
    (-0.2013, 0.02662, (1.6727, 32.2)),
    (-0.1686, 0.5085, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2810322A/example-1")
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
