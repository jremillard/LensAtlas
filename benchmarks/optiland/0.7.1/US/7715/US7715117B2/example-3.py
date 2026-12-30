"""Wide-angle lens, 12 elements, 24.55 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -6.72766e-06, -1.54205e-08, 2.34607e-11, -6.75849e-14),
    21: (0.0, -1.10021e-05, -3.10945e-09, -6.17052e-12, -1.02038e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.063, 2.994, 1.83481),  # 1
    (27.01, 7.815, None),
    (68.21, 3.0, 1.58313),
    (24.275, 7.599, None),
    (108.731, 4.852, 1.883),  # 5
    (-108.705, 1.526, None),
    (-66.658, 2.5, 1.497),
    (32.662, 7.321, 1.83481),
    (-172.465, 8.84, None),
    (547.204, 5.324, 1.83481),  # 10
    (-27.839, 1.9, 1.65412),
    (29.617, 0.875, None),
    (25.336, 5.618, 1.497),
    (-411.804, 4.09, None),
    (INF, 6.627, None),  # 15
    (-17.992, 3.205, 1.804),
    (-16.912, 2.15, 1.80518),
    (-67.13, 0.25, None),
    (86.485, 8.071, 1.618),
    (-29.407, 0.25, None),  # 20
    (-231.324, 5.3, 1.804),
    (-37.889, 38.009, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715117B2/example-3")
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
