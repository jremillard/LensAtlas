"""US10989906B2/example-1: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.4952

ROWS = [  # radius, thickness, index
    (24.2804, 3.0115, 1.78472),  # 1
    (47.9341, 13.2756, None),
    (28.3335, 1.0272, 1.6398),
    (12.7677, 3.1345, None),
    (13.1581, 6.4123, 1.497),  # 5
    (-20.3492, 8.3922, 1.78472),
    (61.2789, 31.4873, None),
    (-12.121, 3.4473, 1.6398),
    (-96.9333, 13.7561, None),
    (-33.2466, 4.4938, 1.78472),  # 10
    (-25.3688, 0.6925, None),
    (9634.5724, 3.996, 1.78472),
    (-48.5903, 46.15999, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10989906B2/example-1")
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
