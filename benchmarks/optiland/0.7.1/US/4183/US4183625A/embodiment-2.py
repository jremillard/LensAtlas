"""Camera lens, 14 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (166.667, 19.12, 1.60327),  # 1
    (355.034, 0.49, None),
    (147.059, 4.9, 1.80454),
    (59.804, 17.16, None),
    (102.941, 3.92, 1.80454),  # 5
    (60.294, 19.61, None),
    (352.446, 4.41, 1.80186),
    (96.314, 19.61, 1.59507),
    (-606.387, 0.49, None),
    (121.569, 3.92, 1.77279),  # 10
    (63.725, 16.67, None),
    (137.76, 29.9, 1.77279),
    (-56.618, 3.92, 1.52),
    (281.863, 12.25, 1.74077),
    (-755.642, 25.98, None),  # 15
    (-196.275, 4.41, 1.79668),
    (230.392, 19.61, 1.51714),
    (-101.407, 0.49, None),
    (-235.294, 3.92, 1.80537),
    (105.779, 22.06, 1.50153),  # 20
    (-89.706, 0.49, None),
    (1960.784, 15.69, 1.58913),
    (-169.466, 190.3494, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183625A/embodiment-2")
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
