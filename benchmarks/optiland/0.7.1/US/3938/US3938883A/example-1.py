"""US3938883A/example-1: camera lens, 9 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (246.8, 19.2, (1.713, 54)),  # 1
    (604.7, 0.4, None),
    (103.5, 6.1, (1.62041, 60.3)),
    (43.6, 23.1, None),
    (183, 4.1, (1.7859, 44.2)),  # 5
    (47.5, 15.8, (1.6727, 32.1)),
    (172.8, 2.0, None),
    (111.4, 5.3, (1.6425, 58.4)),
    (53, 18.5, None),
    (113.5, 43.2, (1.7432, 49.4)),  # 10
    (-91.2, 4.7, None),
    (INF, 6.0, None),  # 12: stop
    (-126.2, 16.0, (1.80518, 25.4)),
    (171.9, 5.5, None),
    (-563, 14.3, (1.52307, 58.4)),  # 15
    (-65.3, 0.4, None),
    (34680, 10.8, (1.6968, 55.7)),
    (-146.9, 166.5879, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3938883A/example-1")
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
