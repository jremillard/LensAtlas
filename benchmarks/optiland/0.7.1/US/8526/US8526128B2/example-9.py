"""Camera lens, 9 elements, 20.3 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.395, -4.702e-05, 7.378e-07, -4.847e-08, 8.724e-10, -7.929e-12, 0.0, 0.0, 0.0),
    16: (0.0, 7.896e-05, -1.45e-06, 7.39e-08, -1.951e-09, 3.221e-11, -3.238e-13, 1.815e-15, -4.343e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.42, 0.9, 1.6188),  # 1
    (10.31, 4.8, None),
    (-19.37, 0.8, 1.497),
    (1198.3, 0.1, None),
    (25.45, 3.5, 1.883),  # 5
    (-15.48, 0.8, 1.8467),
    (-50.44, 1.8, None),
    (INF, 4.39, None),
    (21.94, 4.1, 1.883),
    (-15.09, 0.8, 1.5814),  # 10
    (24.97, 3.6, None),
    (-12.79, 0.8, 1.8467),
    (62.89, 3.5, 1.883),
    (-21.04, 0.1, None),
    (-95.87, 2.1, 1.854),  # 15
    (-26.38, 13.94, None),
    (INF, 2.5, 1.5168),
    (INF, 0.47674, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-9")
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
