"""US2720816A/example-1: camera lens, 3 elements, 3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.266, 0.662, (1.6934, 53.5)),  # 1
    (-8.506, 0.09, None),
    (-2.548, 0.275, (1.6725, 32.2)),
    (0.997, 0.23, None),
    (INF, 0.21, None),  # 5: stop
    (2.548, 0.18, (1.6934, 53.5)),
    (-2.548, 1.9641, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2720816A/example-1")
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
