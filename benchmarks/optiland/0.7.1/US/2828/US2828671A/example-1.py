"""US2828671A/example-1: camera lens, 9 elements, 100 mm, f/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 1.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (167.6, 8.7, (1.6073, 59.5)),  # 1
    (428.3, 0.6, None),
    (93, 8.5, (1.6073, 59.5)),
    (163.8, 1.4, None),
    (53.5, 19.4, (1.717, 47.9)),  # 5
    (872.1, 4.1, (1.5927, 35.4)),
    (33.3, 14.46, None),
    (INF, 10.74, None),  # 8: stop
    (-42.6, 5.4, (1.6483, 33.8)),
    (135.7, 20.5, (1.717, 47.9)),  # 10
    (-58.1, 0.6, None),
    (116.3, 11.0, (1.717, 47.9)),
    (INF, 0.6, None),
    (142.3, 2.9, (1.6259, 35.6)),
    (96.9, 7.8, (1.6385, 55.5)),  # 15
    (518, 46.1076, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2828671A/example-1")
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
