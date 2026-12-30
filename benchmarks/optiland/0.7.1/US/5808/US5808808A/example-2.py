"""Wide-angle lens, 5 elements, 16.087 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.0796e-05, -7.0655e-08, 4.8647e-11, -3.8393e-16),
    2: (0.0, 4.78e-05, 3.0958e-08, 3.3067e-10, -1.0766e-12),
    8: (0.0, 4.0069e-05, -1.7837e-06, 6.5836e-08, -1.818e-09),
    10: (0.0, 6.3131e-05, 2.7381e-07, -2.1398e-12, 1.7554e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (42.1323, 3.311, 1.67),  # 1
    (14.4682, 13.233, None),
    (178.1089, 3.082, 1.84666),
    (-235.7515, 16.094, None),
    (INF, 1.0, None),  # 5
    (11.7987, 1.0, 1.80349),
    (6.5321, 7.777, 1.67),
    (-55.1213, 10.503, None),
    (-7.5141, 2.0, 1.5569),
    (-13.2297, 7.024702, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-2")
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
