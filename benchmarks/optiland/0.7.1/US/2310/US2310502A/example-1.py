"""US2310502A/example-1: camera lens, 4 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.07, 0.11, (1.613, 59.4)),  # 1
    (10, 0.01, None),
    (0.5263, 0.252, (1.613, 59.4)),
    (3.509, 0.011, None),
    (-26.32, 0.21, (1.749, 27.8)),  # 5
    (0.3194, 0.156, None),
    (INF, 0.04, None),  # 7: stop
    (0.5814, 0.11, (1.644, 48.3)),
    (-1.253, 0.3966, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2310502A/example-1")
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
