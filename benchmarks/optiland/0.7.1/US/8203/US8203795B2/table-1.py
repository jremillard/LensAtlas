"""US8203795B2/table-1: camera lens, 12 elements, 58.7 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 58.7 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (86.54, 1.1, (1.84666, 23.8)),  # 1
    (27.448, 7.0, (1.618, 63.4)),
    (-80.567, 0.1, None),
    (30.472, 3.88, (1.883, 40.8)),
    (84.25, 1.8922, None),  # 5
    (INF, 1.0, (1.6727, 32.2)),
    (23.281, 3.191, None),
    (-98.577, 1.0, (1.713, 53.9)),
    (18.42, 3.5, (1.84666, 23.8)),
    (45.542, 13.4085, None),  # 10
    (40.097, 3.03, (1.84666, 23.8)),
    (-506.86, 2.5, None),
    (INF, 16.3183, None),  # 13: stop
    (-35.5, 1.0, (1.84666, 23.8)),
    (42.123, 5.49, (1.497, 81.6)),  # 15
    (-30.96, 0.1, None),
    (109.136, 3.73, (1.883, 40.8)),
    (-57.241, 0.1, None),
    (47.933, 3.33, (1.883, 40.8)),
    (352.589, 2.2302, None),  # 20
    (-102.127, 1.1, (1.62004, 36.3)),
    (40.255, 34.9999, None),
    (INF, 3.7, (1.5168, 64.2)),
    (INF, 0.554, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8203795B2/table-1")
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
