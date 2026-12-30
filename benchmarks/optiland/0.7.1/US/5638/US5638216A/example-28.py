"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d20
    1: (0.16, 2.4, 1.0, 0.9210798),
    2: (1.53, 1.03, 0.33, 1.584201),
    3: (2.34, 0.22, 1.0, 0.9120527),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.002521, -0.03042, -0.005987, 0.002808),
    18: (0.1254, -0.009416, -0.0004522, -0.03136),
}  # fmt: skip


def rows(d5, d11, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.351, 0.157, 1.80518),  # 1
        (3.291, 0.6436, 1.60311),
        (-15.236, 0.0314, None),
        (2.421, 0.3925, 1.6935),
        (4.835, d5, None),  # 5
        (3.499, 0.0785, 1.883),
        (0.981, 0.3913, None),
        (-1.422, 0.0785, 1.60311),
        (1.422, 0.1727, None),
        (1.944, 0.2198, 1.84666),  # 10
        (18.426, d11, None),
        (INF, 0.1884, None),
        (2.472, 0.5181, 1.58313),
        (-3.938, d14, None),
        (3.144, 0.0785, 1.84666),  # 15
        (1.251, 0.0286, None),
        (1.393, 0.6593, 1.58313),
        (-2.66, 0.7378, None),
        (INF, 0.832, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-28")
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
