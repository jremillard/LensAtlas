"""Wide-angle lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (-1.0, 1.5574e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (453.027, 9.783, 1.63246),  # 1
    (59.783, 46.196, None),
    (351.331, 54.348, 1.80411),
    (68.542, 43.478, 1.59507),
    (-1142.44, 0.543, None),  # 5
    (137.125, 65.217, 1.60717),
    (INF, 11.96, None),
    (-434.445, 21.739, 1.58913),
    (-55.435, 8.152, 1.80218),
    (-107.065, 13.315, None),  # 10
    (763.587, 22.283, 1.54739),
    (-114.098, 6.522, 1.80384),
    (258.109, 9.783, None),
    (-282.179, 16.304, 1.62041),
    (-100.419, 0.543, None),  # 15
    (2717.39, 15.217, 1.62041),
    (-203.516, 205.125, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477388A/embodiment-13")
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
