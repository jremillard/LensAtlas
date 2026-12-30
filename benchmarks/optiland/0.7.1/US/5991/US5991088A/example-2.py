"""Illumination lens of a lithography machine with two aspheric plates, 191.791 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 2.14813e-07, -6.32785e-12, -8.10179e-15),
    13: (0.0, -7.90449e-08, -9.49817e-11, 5.85307e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, None),  # 1
    (104.153, 8.0, 1.508456),
    (78.09, 16.239, None),
    (117.76, 23.0, 1.508456),
    (549.967, 0.5, None),  # 5
    (110.038, 14.0, 1.508456),
    (162.457, 132.935, None),
    (318.463, 33.5, 1.508456),
    (-170.079, 29.2, None),
    (INF, 8.0, 1.508456),  # 10
    (INF, 5.6, None),
    (INF, 8.5, 1.508456),
    (INF, 22.8, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991088A/example-2")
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
