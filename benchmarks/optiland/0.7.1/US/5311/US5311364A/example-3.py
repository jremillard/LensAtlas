"""Reproduction lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.029407, -1.4209e-06, 8.66635e-10, -1.95884e-11, -1.16864e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.602, 6.838, 1.816),  # 1
    (149.422, 2.822, 1.81988),
    (40.988, 0.1, None),
    (15.747, 2.773, 1.847),
    (10.67, 10.841, None),  # 5
    (-8.963, 2.038, 1.847),
    (-11.531, 0.1, None),
    (-84.198, 1.256, 1.81871),
    (87.957, 5.062, 1.82891),
    (-20.49, 26.185, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.92546, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-3")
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
