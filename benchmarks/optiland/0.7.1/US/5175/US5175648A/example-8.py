"""Zoom lens, 10 elements, 29.11 to 78.23 mm, f/3.28 to 7.65. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19
    1: (11.49, 9.11, 9.536035),
    2: (6.33, 4.92, 24.5704),
    3: (0.6, 3.2, 44.1351),
}

ASPHERES = {  # surface: K, A4, A6
    10: (-0.092291, 6.04108e-05, 2.56893e-07),
    14: (-0.927832, 5.82285e-05, 4.62679e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-51.613, 1.0, 1.7859),  # 1
        (66.558, 0.5, None),
        (32.12, 1.0, 1.7859),
        (16.301, 1.5, None),
        (19.591, 4.4, 1.74),  # 5
        (76.239, d6, None),
        (22.814, 2.5, 1.72),
        (82.056, 1.0, None),
        (32.032, 1.5, 1.492),
        (164.67, 1.0, None),  # 10
        (153.311, 1.2, 1.72825),
        (13.08, 7.5, 1.51633),
        (-17.476, d13, None),
        (-26.859, 1.5, 1.492),
        (-31.152, 0.8, None),  # 15
        (141.259, 5.0, 1.84666),
        (-49.3, 3.19, None),
        (-12.017, 1.2, 1.7725),
        (161.942, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-8")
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
