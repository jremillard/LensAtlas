"""Reproduction lens, 5 elements, 84.285 mm, f/4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-8.35253, 5.89609e-06, 1.95474e-08, -4.66956e-11, 1.51034e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.667, 5.777, 1.71615),  # 1
    (58.075, 0.1, None),
    (23.951, 7.719, 1.72793),
    (3743.417, 1.5, 1.67764),
    (12.917, 8.853, None),  # 5
    (INF, 5.98, None),
    (-29.479, 1.5, 1.69416),
    (-55.585, 5.28, None),
    (-128.284, 10.0, 1.48914),
    (-19.79, 79.094493, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6909559B2/embodiment-7")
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
