"""US2784643A/example-1: camera lens, 6 elements, 1 mm, f/1.8. Optiland 0.7.1.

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
    (0.7505, 0.09002, (1.71785, 47.9)),  # 1
    (2.70684, 0.001, None),
    (0.39269, 0.16507, (1.6662, 48.7)),
    (INF, 0.01996, (1.67197, 32.3)),
    (0.25649, 0.1473, None),  # 5
    (INF, 0.09262, None),  # 6: stop
    (-0.3187, 0.07026, (1.67197, 32.3)),
    (INF, 0.08982, (1.71785, 47.9)),
    (-0.43515, 0.001, None),
    (2.21163, 0.07984, (1.6662, 48.7)),  # 10
    (-0.88794, 0.6121, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2784643A/example-1")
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
