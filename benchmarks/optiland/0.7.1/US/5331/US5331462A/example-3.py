"""Projection lens, 7 elements, 86.7 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.6256e-06, 6.415e-10, 9.2803e-13, 1.7493e-15),
    4: (0.0, -3.9349e-07, -1.0668e-09, 1.2718e-12, -1.2618e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.765, 3.0, 1.6968),  # 1
    (31.683, 4.62, None),
    (40.253, 3.5, 1.491),
    (36.112, 54.67, None),
    (93.349, 2.5, 1.7725),  # 5
    (42.261, 8.36, 1.69895),
    (291.608, 39.11, None),
    (-185.799, 3.0, 1.84666),
    (123.129, 12.91, 1.51633),
    (-66.397, 0.2, None),  # 10
    (463.509, 5.59, 1.6968),
    (-130.11, 182.554314, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331462A/example-3")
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
