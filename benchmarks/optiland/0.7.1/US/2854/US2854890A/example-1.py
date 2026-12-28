"""US2854890A/example-1: camera lens, 7 elements, 1 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.579, 0.097, (1.6584, 50.8)),  # 1
    (1.787, 0.005, None),
    (0.369, 0.079, (1.6584, 50.8)),
    (0.573, 0.032, (1.6987, 30.1)),
    (0.267, 0.1087, None),  # 5
    (INF, 0.1213, None),  # 6: stop
    (-0.297, 0.055, (1.6204, 60.3)),
    (-0.215, 0.026, (1.575, 41.3)),
    (-3.299, 0.069, (1.6779, 55.3)),
    (-0.422, 0.001, None),  # 10
    (4.25, 0.083, (1.6935, 53.5)),
    (-1.057, 0.6931, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2854890A/example-1")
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
