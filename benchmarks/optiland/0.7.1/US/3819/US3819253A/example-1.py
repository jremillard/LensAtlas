"""US3819253A/example-1: camera lens, 6 elements, 300 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 300 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (89.944, 13.0, (1.48749, 70.1)),  # 1
    (-240.523, 4.0, None),
    (-234.162, 3.0, (1.6935, 53.3)),
    (427.76, 0.1, None),
    (95.45, 11.0, (1.618, 63.4)),  # 5
    (-613.827, 3.0, (1.7398, 31.7)),
    (184.817, 50.0, None),
    (INF, 50.0, None),  # 8: stop
    (-41.868, 2.0, (1.713, 54)),
    (126.591, 4.0, (1.5927, 35.6)),  # 10
    (-57.411, 84.7866, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3819253A/example-1")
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
