"""US2600207A/example-3: camera lens, 8 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.7169, 0.19, (1.7183, 48.1)),  # 1
    (-1.6207, 0.05, (1.5784, 41.2)),
    (1.4925, 0.002, None),
    (0.3021, 0.1012, (1.6155, 55.6)),
    (0.7169, 0.03, (1.7009, 30.2)),  # 5
    (0.227, 0.0689, None),
    (INF, 0.0699, None),  # 7: stop
    (-0.286, 0.03, (1.6993, 41.4)),
    (-1.1751, 0.074, (1.6126, 59.3)),
    (-0.3484, 0.002, None),  # 10
    (3.2154, 0.04, (1.5784, 41.2)),
    (0.5556, 0.15, (1.7183, 48.1)),
    (-0.9311, 0.5671, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2600207A/example-3")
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
