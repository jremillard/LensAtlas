"""Zoom lens, 9 elements, 5.2 to 15 mm, f/2.8 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (16.57, 0.4, 1.0, 5.124575),
    2: (7.03, 5.12, 1.3, 5.128264),
    3: (1.6, 14.38, 1.02, 5.120049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.34112, 0.00020408, -7.44541e-06, 6.31926e-07, -1.63835e-08),
    8: (-0.87529, 9.21866e-06, 2.11793e-06, -9.4283e-08, 0.0),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (14.424, 1.96, 1.6968),  # 1
        (6.106, 2.44, None),
        (-73.56, 0.8, 1.6968),
        (9.657, 1.8, None),
        (20.027, 1.22, 1.82027),  # 5
        (-85.45, d6, None),
        (INF, 0.5, None),
        (7.944, 1.59, 1.58313),
        (109.482, 0.1, None),
        (9.802, 1.42, 1.62299),  # 10
        (14.971, 0.47, None),
        (27.852, 3.5, 1.84666),
        (5.86, 1.1, None),
        (-37.539, 1.06, 1.5168),
        (-11.703, 0.1, None),  # 15
        (9.189, 1.43, 1.48749),
        (249.631, d17, None),
        (16.001, 1.13, 1.48749),
        (-6562.634, d19, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, 1.1, 1.54072),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969878A/example-2")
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
