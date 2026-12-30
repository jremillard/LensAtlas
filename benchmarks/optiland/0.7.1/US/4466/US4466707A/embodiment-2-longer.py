"""Camera lens with exchangeable component, 8 elements, 58.8 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (31.844, 1.3, 1.7552),  # 1
    (17.028, 3.23, 1.65844),
    (32.014, 0.15, None),
    (16.047, 3.56, 1.6968),
    (47.164, 12.85, None),  # 5
    (-17.428, 0.8, 1.6968),
    (16.116, 2.0, 1.54869),
    (169.741, 1.5, None),
    (45.368, 1.3, 1.5927),
    (17.917, 4.59, 1.7725),  # 10
    (-32.833, 5.49, None),
    (-11.1997, 1.7, 1.51742),
    (-17.186, 20.00357, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4466707A/embodiment-2-longer")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
