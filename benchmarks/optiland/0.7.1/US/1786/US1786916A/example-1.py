"""US1786916A/example-1: camera lens, 7 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (86.19, 11.1, (1.64238, 48)),  # 1
    (331.04, 1.7, None),
    (46.35, 16.07, (1.62377, 53)),
    (-1118.78, 2.22, (1.56926, 42.5)),
    (29.19, 10.0, None),  # 5
    (INF, 9.58, None),  # 6: stop
    (-39.81, 5.23, (1.64579, 34)),
    (52.1, 22.2, (1.64238, 48)),
    (-55, 11.74, None),
    (109.69, 11.62, (1.64238, 48)),  # 10
    (-68.2, 2.74, (1.67292, 32.2)),
    (-124.13, 68.2878, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US1786916A/example-1")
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
