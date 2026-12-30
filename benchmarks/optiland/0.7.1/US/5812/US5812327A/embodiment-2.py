"""Camera lens, 2 elements, 7.408 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.1929, -0.00039407, -0.00014333, 5.0607e-06, -3.0841e-07),
    2: (-5.107, -0.0017361, -0.00057085, 2.3311e-05, 2.2019e-07),
    4: (-0.31098, -0.0061367, -0.00014512, 0.00012263, -3.7188e-05),
    5: (6.6661, 0.0023442, 0.0004882, -0.00031412, 1.674e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.754, 3.6523, 1.491),  # 1
    (3.786, 1.1972, None),
    (INF, 1.0, None),
    (3.396, 2.157, 1.491),
    (-10.265, 5.035201, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5812327A/embodiment-2")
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
