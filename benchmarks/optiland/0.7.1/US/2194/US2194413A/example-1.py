"""US2194413A/example-1: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.9013, 0.0812, (1.613, 59.3)),  # 1
    (25.04, 0.0065, None),
    (0.4064, 0.1512, (1.613, 59.3)),
    (0.696, 0.0438, (1.6137, 37.2)),
    (0.2657, 0.1021, None),  # 5
    (INF, 0.09, None),  # 6: stop
    (-0.3047, 0.0438, (1.6468, 33.8)),
    (0.45, 0.1597, (1.6437, 48.3)),
    (-0.4091, 0.002, None),
    (1.746, 0.1015, (1.6437, 48.3)),  # 10
    (-1.001, 0.684, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2194413A/example-1")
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
