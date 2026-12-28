"""US5724193A/embodiment-1: wide-angle lens, 9 elements, 16.79 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.79 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (114.3, 1.5, (1.7725, 49.6)),  # 1
    (13.8, 9.86, None),
    (-60.9, 1.5, (1.804, 46.6)),
    (29.592, 0.1, None),
    (23.707, 9.98, (1.7495, 35.3)),  # 5
    (-17.287, 4.22, (1.8061, 40.9)),
    (-87.167, 16.68, None),
    (INF, 0.7, None),  # 8: stop
    (54.3, 2.45, (1.64769, 33.8)),
    (-54.3, 0.1, None),  # 10
    (22.91, 4.48, (1.48749, 70.2)),
    (-18.81, 6.54, (1.834, 37.2)),
    (-43.621, 0.96, None),
    (666.343, 1.5, (1.80518, 25.4)),
    (22.339, 1.4, None),  # 15
    (520.629, 2.77, (1.6516, 58.5)),
    (-27.09, 40.1291, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5724193A/embodiment-1")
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
