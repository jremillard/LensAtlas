"""US4501474A/embodiment-4: microscope objective, 8 elements, 0.878 mm, NA 0.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.12292

ROWS = [  # radius, thickness, index
    (0.1355, 0.0476, 1.497),  # 1
    (-0.4139, 0.0146, 1.697),
    (-3.1426, 0.0024, None),
    (0.1041, 0.0122, 1.74),
    (0.0672, 0.0646, 1.497),  # 5
    (0.0827, 0.0319, None),
    (-0.097, 0.0122, 1.6583),
    (0.0558, 0.0419, 1.5927),
    (-0.4993, 0.2005, None),
    (-0.1192, 0.0188, 1.51118),  # 10
    (-0.1995, 0.0478, None),
    (0.4113, 0.0319, 1.762),
    (-0.383, 0.06592, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4501474A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
