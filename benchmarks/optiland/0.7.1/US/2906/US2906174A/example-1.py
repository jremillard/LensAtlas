"""US2906174A/example-1: camera lens, 6 elements, 100 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.35, 7.46, (1.6172, 54)),  # 1
    (203.7, 0.58, None),
    (34.69, 12.1, (1.6228, 56.9)),
    (-889.55, 3.6, (1.62045, 38)),
    (22.85, 6.89, None),  # 5
    (INF, 6.0, None),  # 6: stop
    (-70.74, 11.53, (1.62041, 60.3)),
    (-32.52, 2.33, None),
    (-22.91, 2.71, (1.54869, 45.4)),
    (110.27, 14.25, (1.63854, 55.5)),  # 10
    (-33.22, 64.3254, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2906174A/example-1")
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
