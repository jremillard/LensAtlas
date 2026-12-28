"""US2793565A/embodiment-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (113.42, 6.74, (1.6224, 60.3)),  # 1
    (64.09, 72.83, None),
    (75.83, 8.09, (1.6051, 42.2)),
    (INF, 5.39, None),
    (30.48, 9.71, (1.6583, 51)),  # 5
    (167.09, 3.24, (1.6645, 35.9)),
    (21.91, 7.55, None),
    (INF, 8.09, None),  # 8: stop
    (-25.4, 3.24, (1.7588, 26.7)),
    (-37.41, 0.27, None),  # 10
    (-237.54, 9.31, (1.6224, 60.3)),
    (-36.14, 98.7402, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2793565A/embodiment-1")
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
