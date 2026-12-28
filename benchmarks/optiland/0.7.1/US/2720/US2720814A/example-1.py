"""US2720814A/example-1: camera lens, 3 elements, 0.394 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.394 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.242, 0.074, (1.617, 55)),  # 1
    (-0.67, 0.0415, None),
    (-0.21, 0.025, (1.649, 33.8)),
    (0.1495, 0.0132, None),
    (0.325, 0.144, (1.651, 55.8)),  # 5
    (-0.1682, 0.3176, None),  # 6: stop
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2720814A/example-1")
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
