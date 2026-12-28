"""US3545845A/example-1: camera lens, 9 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (221, 10.0, (1.51633, 64.1)),  # 1
    (109.6, 24.0, None),
    (228, 23.5, (1.8363, 30.4)),
    (2495.6, 0.5, None),
    (133.5, 7.5, (1.62041, 60.3)),  # 5
    (43.6, 35.0, None),
    (-110, 35.0, (1.51633, 64.1)),
    (-138.1, 0.5, None),
    (179, 20.0, (1.5569, 48.5)),
    (-247.9, 4.0, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (68.5, 22.0, (1.56883, 56)),
    (-116, 4.5, (1.69895, 30)),
    (63.1, 11.0, None),
    (-124.5, 10.0, (1.58487, 53)),  # 15
    (-73.4, 0.5, None),
    (INF, 9.5, (1.56732, 42.8)),
    (-106.4, 147.9035, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3545845A/example-1")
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
