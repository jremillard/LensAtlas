"""US6038085A/embodiment-1: camera lens, 8 elements, 1 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 1.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.273, 0.593, (1.7725, 49.6)),  # 1
    (2.676, 1.036, None),
    (8.135, 0.663, (1.7725, 49.6)),
    (1.964, 2.698, None),
    (-9.704, 0.628, (1.8061, 40.9)),  # 5
    (6.696, 1.343, (1.84666, 23.8)),
    (-5.864, 0.872, None),
    (INF, 1.374, None),  # 8: stop
    (10.535, 0.419, (1.84666, 23.8)),
    (2.619, 1.867, (1.54814, 45.8)),  # 10
    (-4.9, 0.052, None),
    (4.449, 0.419, (1.84666, 23.8)),
    (2.315, 1.985, (1.7725, 49.6)),
    (-7.807, 1.657, None),
    (INF, 1.744, (1.5168, 64.2)),  # 15
    (INF, -0.0002, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6038085A/embodiment-1")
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
