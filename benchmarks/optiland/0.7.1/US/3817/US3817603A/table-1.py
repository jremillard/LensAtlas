"""US3817603A/table-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (139.28, 6.99, (1.816, 46.8)),  # 1
    (-16328.5, 0.19, None),
    (44.89, 7.99, (1.816, 46.8)),
    (94.93, 5.17, None),
    (205.55, 4.73, (1.72825, 28.3)),  # 5
    (34.83, 11.23, None),
    (INF, 7.75, None),  # 7: stop
    (-38.37, 4.82, (1.6668, 33.1)),
    (728.12, 9.01, (1.816, 46.8)),
    (-52.83, 0.19, None),  # 10
    (460.21, 5.53, (1.816, 46.8)),
    (-109.11, 71.5582, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3817603A/table-1")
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
