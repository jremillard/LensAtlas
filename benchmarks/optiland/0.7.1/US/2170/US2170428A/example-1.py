"""US2170428A/example-1: camera lens, 4 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (85.4, 7.7, (1.6138, 56.3)),  # 1
    (-500, 0.5, None),
    (44.5, 19.0, (1.6138, 56.3)),
    (70, 4.5, None),
    (-135, 2.0, (1.7174, 29.5)),  # 5: stop
    (34.3, 19.0, None),
    (146, 8.0, (1.6138, 56.3)),
    (-46.8, 63.2102, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2170428A/example-1")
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
