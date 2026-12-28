"""US7239455B2/example-1: telephoto lens, 9 elements, 291.95 mm, f/4.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 291.95 / 4.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.668, 8.94, (1.70154, 41.1)),  # 1
    (154.99, 13.27, None),
    (127.54, 2.9, (1.8061, 33.3)),
    (48.901, 0.48, None),
    (48.803, 16.36, (1.43875, 95)),  # 5
    (-1650.8, 0.25, None),
    (81.457, 30.0, (1.62041, 60.4)),
    (227.58, 5.55, None),
    (1463.5, 4.2, (1.80518, 25.5)),
    (-88.987, 2.8, (1.744, 44.8)),  # 10
    (69.551, 32.87, None),
    (INF, 37.08, None),  # 12: stop
    (147.6, 3.0, (1.7432, 49.3)),
    (59.167, 16.37, None),
    (73.26, 2.1, (1.80518, 25.5)),  # 15
    (42.11, 8.54, (1.8061, 33.3)),
    (205.07, 70.1765, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7239455B2/example-1")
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
