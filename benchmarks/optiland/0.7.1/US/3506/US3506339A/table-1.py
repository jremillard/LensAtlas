"""US3506339A/table-1: camera lens, 7 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (500, 19.05, (1.67003, 47.2)),  # 1
    (6899.728, 0.53, None),
    (82, 4.2, (1.62041, 60.3)),
    (42.739, 33.7, None),
    (-180, 57.0, (1.6516, 58.5)),  # 5
    (-197.913, 0.5, None),
    (80, 14.0, (1.72, 42)),
    (-725.315, 9.746, None),
    (INF, 4.754, None),  # 9: stop
    (-74, 2.0, (1.69895, 30)),  # 10
    (112.6, 6.0, None),
    (-270, 7.0, (1.62041, 60.3)),
    (-54.31, 0.3, None),
    (-1000, 6.0, (1.62041, 60.3)),
    (-107.077, 135.5554, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3506339A/table-1")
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
