"""US3584935A/example-1: camera lens, 15 elements, 35.992 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 35.992 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (266, 2.8, (1.80518, 25.5)),  # 1
    (104.5, 7.4, (1.64, 60.2)),
    (INF, 0.1, None),
    (64.25, 6.5, (1.62041, 60.3)),
    (191.282, 2.246, None),  # 5
    (501.01, 3.7, (1.80518, 25.5)),
    (-144.785, 1.5, (1.67003, 47.2)),
    (26.326, 6.8, None),
    (470.07, 1.5, (1.62041, 60.3)),
    (46.61, 5.5, None),  # 10
    (39.703, 3.0, (1.80518, 25.5)),
    (69.777, 45.122, None),
    (70, 3.0, (1.62041, 60.3)),
    (-86.56, 0.1, None),
    (41.61, 5.0, (1.64, 60.2)),  # 15
    (-54, 0.9, (1.80518, 25.5)),
    (876.482, 1.194, None),
    (INF, 3.0, None),  # 18: stop
    (-64.08, 1.0, (1.6968, 55.6)),
    (24.08, 5.8, (1.71736, 29.5)),  # 20
    (38.585, 5.0, None),
    (-122.5, 5.0, (1.8061, 41)),
    (-38.25, 4.2, None),
    (INF, 8.0, (1.755, 52.4)),
    (-23.77, 1.5, (1.7552, 27.5)),  # 25
    (-83.107, 48.4828, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3584935A/example-1")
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
