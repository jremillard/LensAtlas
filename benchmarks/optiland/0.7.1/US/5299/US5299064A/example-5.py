"""Zoom lens, 11 elements, 1 to 7.61 mm, f/1.85 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.22, 2.37, 0.65, 0.51, 0.145344),
    2: (1.51, 1.07, 0.29, 0.87, 0.1446623),
    3: (2.27, 0.31, 0.67, 0.49, 0.1451094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.032707, -0.0408191, -0.0144857, -0.0053892, -0.000540381),
    16: (-0.14898, -0.0228095, -0.00971976, 0.098546, 0.00230539),
    17: (3.09224, 0.025564, -0.0738614, 0.285616, -0.385806),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (9.764, 0.1591, 1.80518),  # 1
        (3.415, 1.2599, 1.51633),
        (-9.5968, 0.0455, None),
        (2.8931, 0.6386, 1.717),
        (12.0058, d5, None),  # 5
        (32.162, 0.1136, 1.883),
        (1.1959, 0.3864, None),
        (-1.3785, 0.1136, 1.755),
        (1.5679, 0.4091, 1.84666),
        (-8.4546, d10, None),  # 10
        (INF, 0.22, None),
        (1.4025, 0.6364, 1.58313),
        (32.231, d13, None),
        (1.7561, 0.1136, 1.84666),
        (0.9631, 0.0797, None),  # 15
        (1.1258, 0.741, 1.58313),
        (-2.4231, d17, None),
        (-2.4287, 0.1136, 1.7552),
        (-8.8317, 0.4545, None),
        (INF, 0.9091, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5299064A/example-5")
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
