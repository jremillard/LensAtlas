"""US2854889A/example-1: camera lens, 4 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.42971, 0.098, (1.691, 54.8)),  # 1
    (-1.15325, 0.021, (1.54869, 45.4)),
    (3.06847, 0.05675, None),
    (INF, 0.02486, None),  # 4: stop
    (-0.59064, 0.01872, (1.6398, 34.6)),  # 5
    (0.40928, 0.1064, None),
    (1.83931, 0.07046, (1.691, 54.8)),
    (-0.48906, 0.7981, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2854889A/example-1")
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
