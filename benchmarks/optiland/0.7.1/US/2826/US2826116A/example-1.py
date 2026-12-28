"""US2826116A/example-1: camera lens, 5 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.448, 0.04, (1.6584, 50.8)),  # 1
    (1.425, 0.003, None),
    (0.314, 0.074, (1.6676, 41.9)),
    (0.638, 0.026, None),
    (0.849, 0.027, (1.74, 28.2)),  # 5
    (0.201, 0.101, None),
    (INF, 0.08, None),  # 7: stop
    (-0.239, 0.019, (1.6645, 35.9)),
    (-0.368, 0.003, None),
    (-3.551, 0.096, (1.6935, 53.5)),  # 10
    (-0.328, 0.738, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2826116A/example-1")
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
