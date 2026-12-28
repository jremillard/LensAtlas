"""US4673258A/embodiment-1: camera lens, 8 elements, 102.5 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 102.5 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.096, 2.2, (1.80518, 25.43)),  # 1
    (44.325, 1.3, None),
    (46.36, 6.1, (1.62041, 60.29)),
    (798.824, 3.5, None),
    (-85.141, 1.5, (1.713, 53.93)),  # 5
    (88.239, 2.0, (1.80518, 25.43)),
    (617.791, 36.47, None),
    (INF, 1.599, None),  # 8: stop
    (55.51, 1.6, (1.84666, 23.83)),
    (28.939, 1.1, None),  # 10
    (32.136, 4.5, (1.72, 52.14)),
    (-82.898, 31.132, None),
    (220.759, 4.0, (1.67339, 29.25)),
    (-30.975, 1.5, (1.744, 44.93)),
    (41.862, 38.5922, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4673258A/embodiment-1")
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
