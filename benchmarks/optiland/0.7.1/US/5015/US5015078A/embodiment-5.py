"""Single aspheric lens for optical discs, NA 0.35, center thickness 0.74286 f, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.83  # um
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (0.0, 0.00973024, -0.291351, -0.0629091, 0.882125, -5.4284, 8.42331, -2.39636, -11.1361, 4.13641),
    2: (-15.0, 0.0384969, -0.260168, 2.97888, -10.46993, 0.323153, 21.8406, 118.423, -126.987, -601.201),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.680653, 0.74286, 1.57532),  # 1
    (-2.23585, 0.57302, None),
    (INF, 0.04286, 1.50974),
    (INF, 0.0, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015078A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["working_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
