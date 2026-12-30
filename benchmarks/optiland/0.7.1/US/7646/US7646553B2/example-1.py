"""Miniature camera lens, 3 elements, 4.48 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.64052971, -0.0025176297, 0.014873782, -0.013524321, 0.0047745052),
    2: (1.4982203, -0.01318375, 0.0081737234, -0.014045167, 0.019222229),
    4: (0.022842, 0.0045326867, -0.21564584, 0.17884819, -0.12781283),
    5: (0.2334613, -0.012983852, -0.01461719, -0.0093859672, 0.0067788275),
    6: (-5.0, -0.23227104, 0.057072422, 0.00015872553, -0.0009276617),
    7: (-7.0, -0.10446996, 0.020883036, -0.0025247656, 9.5140585e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.922, 0.871, 1.62971),  # 1
    (6.04, 0.215, None),
    (INF, 0.881, None),
    (-3.736, 0.794, 1.5834),
    (-2.547, 0.346, None),  # 5
    (4.21, 0.6, 1.53048),
    (1.563, 0.483, None),
    (INF, 0.5, 1.5168),
    (INF, 0.388976, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646553B2/example-1")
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
