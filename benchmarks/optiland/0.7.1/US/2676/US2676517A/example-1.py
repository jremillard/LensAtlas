"""US2676517A/example-1: camera lens, 8 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.242, 0.065, (1.6134, 59.3)),  # 1
    (0.5714, 0.031, None),
    (0.5405, 0.031, (1.6048, 43.8)),
    (0.1739, 0.02, None),
    (0.2985, 0.04, (1.6134, 59.3)),  # 5
    (-0.8, 0.02, (1.5304, 52)),
    (0.4039, 0.024, None),
    (INF, 0.024, None),  # 8: stop
    (-0.5794, 0.02, (1.5304, 52)),
    (0.5, 0.036, (1.6134, 56.8)),  # 10
    (-0.3846, 0.02, None),
    (-0.2, 0.031, (1.6048, 43.8)),
    (-0.8333, 0.026, None),
    (-1.0526, 0.055, (1.6134, 59.3)),
    (-0.2447, 0.7747, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2676517A/example-1")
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
