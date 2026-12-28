"""US2731884A/table-1: camera lens, 3 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.43818, 0.0625, (1.69086, 54.7)),  # 1
    (INF, 0.11786, None),
    (-0.543, 0.01659, (1.68734, 31.3)),
    (0.44599, 0.05418, None),
    (INF, 0.04999, None),  # 5: stop
    (3.08335, 0.06057, (1.71683, 47.9)),
    (-0.4348, 0.8179, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2731884A/table-1")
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
