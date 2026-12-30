"""Camera lens, 4 elements, 1 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.034218217, -0.0031262495, -0.0003668106, 9.3735651e-05),
    4: (0.0, 6.4929823e-05, 0.040967634, -0.022454456, 0.0040608674),
    8: (0.0, -0.090511761, 0.059798747, -0.025137363, 0.0041193885),
    9: (0.0, 0.077338867, -0.085749292, 0.076864636, -0.012366457),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.63381, 0.62999, 1.77249),  # 1
    (2.82026, 1.86897, None),
    (-10.74864, 0.55999, 1.53048),
    (1.94062, 0.94499, None),
    (3.54825, 1.17598, 1.80518),  # 5
    (-5.71192, 0.90299, None),
    (INF, 0.89599, None),
    (13.75076, 1.07098, 1.53048),
    (-1.38598, 0.80416, None),
    (INF, 0.85399, 1.546),  # 10
    (INF, 0.21, 1.5255),
    (INF, 0.604154, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7551373B2/example-1")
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
