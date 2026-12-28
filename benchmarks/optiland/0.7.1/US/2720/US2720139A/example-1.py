"""US2720139A/example-1: camera lens, 5 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.56869, 0.09265, (1.744, 44.7)),  # 1
    (1.14447, 0.03706, None),
    (0.31689, 0.11313, (1.691, 54.8)),
    (0.84262, 0.00488, None),
    (0.99131, 0.03413, (1.7, 30.3)),  # 5
    (0.20529, 0.1142, None),
    (INF, 0.11011, None),  # 7: stop
    (-0.22608, 0.02926, (1.728, 28.3)),
    (-0.31689, 0.00146, None),
    (-5.91865, 0.07558, (1.691, 54.8)),  # 10
    (-0.35226, 0.6281, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2720139A/example-1")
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
