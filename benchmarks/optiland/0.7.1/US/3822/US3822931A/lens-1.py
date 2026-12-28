"""US3822931A/lens-1: microscope objective, 8 elements, 2.09 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.762

ROWS = [  # radius, thickness, index
    (-3.802, 5.05, 1.486),  # 1
    (-8.619, 7.96, None),
    (19.9, 1.65, 1.434),
    (-19.9, 0.12, None),
    (6.56, 2.35, 1.434),  # 5
    (-9.253, 0.64, 1.834),
    (10.054, 1.93, 1.434),
    (-14.054, 0.12, None),
    (5.67, 1.6, 1.434),
    (24.87, 0.1, None),  # 10
    (2.978, 1.28, 1.486),
    (4.661, 0.07, None),
    (1.608, 1.89, 1.516),
    (1.262, 0.492, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3822931A/lens-1")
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
