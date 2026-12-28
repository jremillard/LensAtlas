"""US2968221A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (45.8, 5.5, (1.6668, 33.1)),  # 1
    (83, 0.12, None),
    (30.6, 9.8, (1.6935, 53.5)),
    (109.2, 2.1, (1.6889, 31.1)),
    (19.8, 9.4, None),  # 5
    (INF, 10.0, None),  # 6: stop
    (-18.3, 2.4, (1.7283, 28.3)),
    (-24.3, 0.12, None),
    (-123, 7.8, (1.6204, 60.3)),
    (-28, 78.3744, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2968221A/example-1")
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
