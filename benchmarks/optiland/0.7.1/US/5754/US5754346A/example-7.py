"""Zoom lens, 10 elements, 1 to 9.71 mm, f/1.85 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 3.36, 1.25, 0.947443),
    2: (2.64, 0.48, 0.5, 2.106859),
    3: (3.7, 0.21, 0.94, 0.883031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.39784e-09, -0.0192145, -0.000520848, -0.00012779, -1.84954e-05),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (14.512, 0.25, 1.84666),  # 1
        (5.541, 0.19, None),
        (6.717, 0.83, 1.6968),
        (-37.942, 0.04, None),
        (4.019, 0.83, 1.6968),  # 5
        (17.09, d6, None),
        (13.331, 0.17, 1.7725),
        (1.153, 0.57, None),
        (-2.72, 0.15, 1.72),
        (2.327, 0.21, None),  # 10
        (2.791, 0.47, 1.84666),
        (-37.301, d12, None),
        (INF, 0.32, None),
        (11.911, 0.64, 1.58313),
        (-2.871, d15, None),  # 15
        (9.392, 0.17, 1.84666),
        (2.315, 0.72, 1.51633),
        (-3.924, 0.21, None),
        (-23.211, 0.51, 1.48749),
        (-2.859, 1.06, None),  # 20
        (INF, 1.06, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-7")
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
