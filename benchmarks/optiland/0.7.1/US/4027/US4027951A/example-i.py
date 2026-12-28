"""US4027951A/example-i: microscope objective, 6 elements, 67.985 mm, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.8776

ROWS = [  # radius, thickness, index
    (20.38, 3.1, 1.50032),  # 1
    (-18.85, 1.0, 1.7495),
    (-360.0, 0.1, None),
    (12.7, 2.8, 1.51823),
    (54.8, 16.7, None),  # 5
    (-5.487, 0.5, 1.713),
    (16.0, 3.0, 1.74077),
    (-45.0, 13.1, None),
    (600.0, 2.2, 1.58913),
    (-14.8, 5.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4027951A/example-i")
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
