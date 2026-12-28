"""US4143944A/example-1: camera lens, 10 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (118, 18.0, (1.7432, 49.4)),  # 1
    (357, 0.86, None),
    (208.2, 3.43, (1.51633, 64.1)),
    (48.1, 25.14, None),
    (257.1, 7.23, (1.51633, 64.1)),  # 5
    (71.6, 11.43, None),
    (102.5, 44.05, (1.8061, 40.9)),
    (-61.9, 8.66, (1.62588, 35.7)),
    (-782.2, 10.07, None),
    (INF, 9.64, None),  # 10: stop
    (-110.2, 12.43, (1.734, 51.5)),
    (-68.2, 3.43, (1.80518, 25.4)),
    (295.4, 10.0, None),
    (-334.3, 12.43, (1.734, 51.5)),
    (-96, 0.29, None),  # 15
    (-714.7, 11.43, (1.713, 53.9)),
    (-120.5, 2.86, None),
    (442.1, 11.09, (1.757, 47.9)),
    (-359.7, 107.5685, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4143944A/example-1")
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
