"""Dot projector lens, 3 lenses, 4 mm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.1638, 0.16697, 0.040416, -6.257, 49.114, -170.95, 290.38, -198.34),
    2: (0.3092, 0.63221, 16.25, -357.64, 5514.7, -45326.0, 198750.0, -348620.0),
    3: (-3.9809, -1.6539, 20.888, -69.103, 116.08, -107.8, 51.813, -9.9543),
    4: (-10.139, -1.607, 20.394, -123.88, 726.83, -2875.9, 6379.6, -5930.2),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8238, 0.7858, 1.63),  # 1
    (1.0212, 0.8149, None),
    (-0.5111, 0.28, 1.63),
    (-0.7742, 0.6603, None),
    (-1.4435, 0.489, 1.79),  # 5
    (-1.0159, -0.3, None),
    (INF, 700.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11714266B2/example-4")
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
