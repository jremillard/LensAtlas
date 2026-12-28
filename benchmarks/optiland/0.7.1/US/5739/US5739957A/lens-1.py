"""US5739957A/lens-1: microscope objective, 10 elements, 9 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (-21.826, 1.7, 1.48749),  # 1
    (14.391, 5.0, 1.58144),
    (-34.346, 4.99, None),
    (24.249, 1.7, 1.59551),
    (12.709, 7.0, 1.43389),  # 5
    (-10.768, 1.6, 1.6134),
    (104.259, 0.41, None),
    (14.333, 3.68, 1.56907),
    (70.158, 4.21, None),
    (8.585, 4.5, 1.43389),  # 10
    (-19.488, 1.5, 1.59551),
    (11.135, 2.7, None),
    (6.142, 2.0, 1.56907),
    (26.297, 0.17, None),
    (3.43, 2.9, 1.7865),  # 15
    (2.757, 0.83, None),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739957A/lens-1")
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
