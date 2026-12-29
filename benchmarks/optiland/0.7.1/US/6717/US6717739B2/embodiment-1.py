"""US6717739B2/embodiment-1: stereo microscope objective, 8 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 56.18  # printed for the strongest magnification

ROWS = [  # radius, thickness, index
    (240.91, 28.09, 1.497),  # 1
    (-425.0, 14.33, None),
    (-103.47, 10.36, 1.61336),
    (162.05, 23.85, 1.80518),
    (-1128.57, 0.5, None),  # 5
    (572.97, 9.99, 1.61336),
    (119.86, 52.31, 1.497),
    (-137.39, 0.25, None),
    (145.47, 9.99, 1.80518),
    (76.18, 41.95, 1.497),  # 10
    (-2181.33, 1.25, None),
    (65.47, 48.69, 1.497),
    (291.92, 42.15251, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6717739B2/embodiment-1")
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
