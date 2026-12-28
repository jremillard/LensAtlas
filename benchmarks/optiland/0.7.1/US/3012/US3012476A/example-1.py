"""US3012476A/example-1: camera lens, 7 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (93.062, 12.25, (1.79128, 47.4)),  # 1
    (418.915, 2.5, None),
    (42.327, 14.75, (1.64515, 57.8)),
    (150.094, 5.596, (1.69416, 30.9)),
    (30.002, 10.25, None),  # 5
    (INF, 10.0, None),  # 6: stop
    (-38.777, 4.058, (1.67158, 32.9)),
    (81.631, 15.25, (1.74793, 44.7)),
    (-58.885, 0.5, None),
    (583.188, 6.75, (1.79128, 47.4)),  # 10
    (-176.5, 0.5, None),
    (300.246, 5.096, (1.79128, 47.4)),
    (-400.825, 54.4221, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3012476A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
