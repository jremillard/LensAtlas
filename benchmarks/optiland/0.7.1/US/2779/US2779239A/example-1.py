"""US2779239A/example-1: camera lens, 6 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4329, 0.047, (1.6166, 36.6)),  # 1
    (0.2465, 0.083, (1.697, 54.7)),
    (0.824, 0.002, None),
    (0.29, 0.07, (1.74, 28.2)),
    (0.2021, 0.08321, None),  # 5
    (INF, 0.10679, None),  # 6: stop
    (-0.209, 0.021, (1.6889, 31.1)),
    (-0.2671, 0.001, None),
    (-1.291, 0.131, (1.6583, 57.1)),
    (-0.246, 0.029, (1.5673, 42.8)),  # 10
    (-0.392, 0.6854, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2779239A/example-1")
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
