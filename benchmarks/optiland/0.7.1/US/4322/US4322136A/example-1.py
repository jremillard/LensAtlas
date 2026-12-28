"""US4322136A/example-1: microscope objective, 7 elements, 1 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.6

ROWS = [  # radius, thickness, index
    (0.646, 0.165, 1.729),  # 1
    (-15.702, 0.011, None),
    (0.376, 0.17, 1.493),
    (-3.22, 0.122, 1.719),
    (0.199, 0.131, None),  # 5
    (-0.274, 0.312, 1.74),
    (1.431, 0.149, 1.493),
    (-0.467, 0.011, None),
    (9.262, 0.091, 1.804),
    (-1.483, 0.011, None),  # 10
    (0.618, 0.201, 1.773),
    (-5.203, 0.356, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4322136A/example-1")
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
