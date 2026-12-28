"""US2298090A/example-1: camera lens, 3 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.346, 0.109, (1.574, 57.5)),  # 1
    (INF, 0.02264, None),
    (INF, 0.08736, None),  # 3: stop
    (-0.6443, 0.031, (1.697, 30.7)),
    (0.3571, 0.11, None),  # 5
    (1.205, 0.085, (1.901, 42.5)),
    (-0.7364, 0.7285, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2298090A/example-1")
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
