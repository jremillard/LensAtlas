"""Dot projector lens, 3 lenses, 4.4799 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 6  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.3022, 0.70854, -0.93961, -1.2096, 12.898, -34.832, 45.418, -27.5),
    2: (32.459, -0.13635, 0.4774, -7.0429, 36.605, -96.541, 120.5, -59.888),
    3: (-18.394, -3.7623, 19.675, 21.081, -4327.5, 62773.0, -387710.0, 895650.0),
    4: (-89.439, -0.42017, 5.1486, -15.594, -428.69, 6544.4, -35121.0, 66734.0),
    5: (-9.4067, -0.041194, 0.060217, -0.27462, 1.6378, -3.8851, 4.4619, -1.9172),
    6: (-0.30445, -0.0032066, -0.10813, 0.72442, -2.5574, 5.0877, -5.1876, 2.172),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.962418, 0.484, 1.6337),  # 1
    (4.433624, 0.936, None),
    (-0.96607, 0.216, 1.9638),
    (11.10019, 0.836, None),
    (-2.96312, 0.488, 1.9638),  # 5
    (-1.22862, 399.744, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996447B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
