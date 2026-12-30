"""Camera lens, 5 elements, 6.19 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001592999, 6.717857e-07, 6.87177e-09, 1.673892e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.0393, 2.25, 1.835),  # 1
    (5.0265, 8.0, None),
    (13.0974, 1.78234, 1.84666),
    (-1141.4483, 5.83976, None),
    (-21.5516, 1.17816, 1.84666),  # 5
    (6.0387, 2.83105, 1.72),
    (-10.5416, 0.2, None),
    (12.1764, 1.98064, 1.835),
    (-12315.2709, 3.0, None),
    (INF, 4.328, 1.51633),  # 10
    (INF, 4.219144, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6222685B1/example-4")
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
