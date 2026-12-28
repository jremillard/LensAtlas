"""US2687064A/example-1: camera lens, 6 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.57, 8.58, (1.6911, 54.8)),  # 1
    (240.32, 0.38, None),
    (36.81, 10.11, (1.6911, 54.8)),
    (74.38, 7.44, (1.48, 70)),
    (-348.9, 2.29, (1.681, 32)),  # 5
    (25.22, 5.73, None),
    (INF, 4.0, None),  # 7: stop
    (-144.95, 7.63, (1.5, 56.5)),
    (45.78, 17.17, (1.717, 47.9)),
    (-82.12, 54.6976, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2687064A/example-1")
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
