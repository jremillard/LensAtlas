"""US2730015A/example-1: camera lens, 6 elements, 1 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 4.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.22544, 0.0218, (1.69842, 30.1)),  # 1
    (0.1923, 0.01574, None),
    (0.24219, 0.04238, (1.62094, 60.2)),
    (-1.57425, 0.01274, (1.52584, 51.3)),
    (0.28821, 0.06977, None),  # 5
    (INF, 0.0598, None),  # 6: stop
    (-0.28821, 0.01274, (1.52584, 51.3)),
    (1.57425, 0.04238, (1.62094, 60.2)),
    (-0.24219, 0.02422, None),
    (-0.16106, 0.0218, (1.5325, 46.2)),  # 10
    (-0.18237, 0.8508, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2730015A/example-1")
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
