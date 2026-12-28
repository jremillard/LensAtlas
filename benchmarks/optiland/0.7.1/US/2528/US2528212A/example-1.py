"""US2528212A/example-1: camera lens, 7 elements, 1 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.7928, 0.1038, (1.6915, 55)),  # 1
    (2.9671, 0.0021, None),
    (0.5066, 0.1405, (1.6915, 55)),
    (-2.9671, 0.0519, (1.6226, 39.5)),
    (0.7928, 0.0415, None),  # 5
    (-2.9671, 0.0415, (1.6535, 33.5)),
    (0.3313, 0.077, None),
    (INF, 0.03, None),  # 8: stop
    (0.9957, 0.1558, (1.6915, 55)),
    (-0.2885, 0.0415, (1.5736, 52)),  # 10
    (0.8116, 0.0104, None),
    (0.7645, 0.0935, (1.7181, 48.1)),
    (-2.0087, 0.5263, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2528212A/example-1")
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
