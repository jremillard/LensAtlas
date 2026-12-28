"""US5623371A/example-1: camera lens, 9 elements, 51.25 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 51.25 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-39.2667, 1.7, (1.74077, 27.79)),  # 1
    (-78.065, 0.14, None),
    (52.2906, 3.399, (1.83481, 42.72)),
    (-71.9177, 2.0797, None),
    (24.7464, 2.694, (1.83481, 42.72)),  # 5
    (49.8603, 0.84, None),
    (451.2577, 1.15, (1.57501, 41.49)),
    (17.4021, 3.8711, None),
    (INF, 5.14, None),  # 9: stop
    (-14.452, 1.45, (1.69895, 30.12)),  # 10
    (-653.482, 4.094, (1.7725, 49.6)),
    (-20.0807, 0.298, None),
    (-108.7353, 2.382, (1.83481, 42.72)),
    (-34.3854, 0.83, None),
    (-60.7588, 4.977, (1.58144, 40.77)),  # 15
    (-21.6357, 0.554, None),
    (-21.4059, 1.9, (1.834, 37.17)),
    (-38.0724, 38.5015, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5623371A/example-1")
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
