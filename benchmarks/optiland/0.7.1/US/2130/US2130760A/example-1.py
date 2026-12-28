"""US2130760A/example-1: camera lens, 8 elements, 0.99 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.99 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6921, 0.082, (1.613, 59.3)),  # 1
    (2.632, 0.001, None),
    (0.385, 0.062, (1.621, 60.4)),
    (0.6985, 0.04, (1.576, 41.4)),
    (0.201, 0.054, (1.621, 60.4)),  # 5
    (0.25, 0.08, None),
    (INF, 0.08, None),  # 7: stop
    (-0.289, 0.054, (1.621, 60.4)),
    (-0.2132, 0.04, (1.576, 41.4)),
    (-5, 0.045, (1.623, 56.4)),  # 10
    (-0.4071, 0.001, None),
    (2.632, 0.06, (1.623, 56.4)),
    (-0.8862, 0.704, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2130760A/example-1")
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
