"""US2721501A/example-1: camera lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.43, 4.6, (1.66994, 47.2)),  # 1
    (181.91, 0.46, None),
    (26.44, 13.45, (1.56536, 55.8)),
    (-218.39, 3.1, (1.68981, 31.2)),
    (19.52, 16.71, None),  # 5
    (INF, 8.0, None),  # 6: stop
    (69.31, 2.53, (1.72747, 28.4)),
    (224.83, 47.6993, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2721501A/example-1")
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
