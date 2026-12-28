"""US3884557A/embodiment-1: camera lens, 5 elements, 51.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 51.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.549, 4.13, (1.72, 43.7)),  # 1
    (47.203, 0.25, None),
    (14.356, 4.26, (1.67003, 47.25)),
    (70.08, 1.3, (1.6727, 32.1)),
    (9.613, 5.25, None),  # 5
    (INF, 5.65, None),  # 6: stop
    (-10.177, 1.54, (1.76182, 26.55)),
    (-13.869, 0.2, None),
    (-54.008, 3.66, (1.67, 57.33)),
    (-15.167, 37.1487, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3884557A/embodiment-1")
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
