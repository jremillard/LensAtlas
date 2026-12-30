"""Zoom lens, 14 elements, 6 to 93 mm, f/2.88 to 4.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d19, d23, d25
    1: (1.0, 22.148, 2.51, 8.251, 0.99936),
    2: (16.824, 5.182, 4.194, 14.72, 0.99947),
    3: (28.406, 1.153, 23.349, 1.0, 1.001572),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -0.00015717526, -1.9389654e-06, -1.5573656e-07, 6.9643896e-09, -4.9551177e-10),
    20: (0.0, -3.4607537e-05, -6.1736587e-07, 3.633422e-07, -1.2239069e-08, 0.0),
    23: (0.0, -1.0389724e-05, -2.9111256e-06, 6.4550962e-07, -2.7171011e-08, 2.6629674e-10),
}  # fmt: skip


def rows(d6, d12, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (56.592, 2.0, 1.84666),  # 1
        (34.012, 0.01, 1.514),
        (34.012, 4.828, 1.497),
        (-401.072, 0.1, None),
        (29.243, 3.704, 1.713),  # 5
        (79.633, d6, None),
        (47.466, 1.1, 1.883),
        (7.783, 6.027, None),
        (-19.146, 0.9, 1.497),
        (10.715, 0.01, 1.514),  # 10
        (10.715, 2.34, 1.84666),
        (35.459, d12, None),
        (INF, 1.0, None),
        (9.256, 1.823, 1.497),
        (44.034, 5.722, None),  # 15
        (-169.73, 2.019, 1.497),
        (-6.927, 1.069, None),
        (-6.076, 0.9, 1.71736),
        (-12.756, d19, None),
        (15.521, 2.131, 1.53048),  # 20
        (-45.628, 0.01, 1.514),
        (-45.628, 0.9, 1.62017),
        (-1775.757, d23, None),
        (INF, 3.5, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7489451B2/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
