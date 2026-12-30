"""Wide-angle lens, 4 elements, 1 mm, f/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0326049, -0.000173396, -0.00179759),
    4: (0.0, -0.0556346, 0.439405, -0.06297),
    5: (0.0, -0.447881, -0.0740999, -0.0723506),
    6: (0.0, -0.0669872, -0.0650344, -0.0107138),
    9: (0.0, -0.376689, -0.375298, -0.18281),
    10: (0.0, 0.0536738, -0.37772, 0.0709463),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.167, 0.35, 1.5311),  # 1
    (1.555, 0.99, None),
    (-6.566, 0.35, 1.5311),
    (1.8, 0.44, None),
    (1.238, 0.71, 1.585),  # 5
    (-1.087, 0.03, None),
    (INF, 0.06, None),
    (INF, 0.49, None),
    (17.298, 0.86, 1.5311),
    (-10.313, 0.67, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10642005B2/example-11")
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
