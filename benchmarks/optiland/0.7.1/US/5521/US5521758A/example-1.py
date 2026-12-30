"""Zoom lens with image stabilization, 11 elements, 1 to 9.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d24
    1: (0.06, 3.14, 1.21, 0.9249443),
    2: (2.08, 1.12, 0.51, 1.620583),
    3: (2.95, 0.25, 1.24, 0.9093377),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000156712, 0.0, 0.0, 0.0),
    16: (3.25725, -0.0552222, -0.0040601, -0.0153076, -0.00658462),
}  # fmt: skip


def rows(d8, d14, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.2659, 1.58313),  # 1
        (INF, 0.31, None),
        (5.9024, 0.2347, 1.80518),
        (3.0011, 1.0169, 1.6228),
        (19.0117, 0.0313, None),  # 5
        (3.8646, 0.5632, 1.7725),
        (12.5153, 0.29, None),
        (INF, d8, None),
        (10.3513, 0.1095, 1.7725),
        (1.1593, 0.37, None),  # 10
        (-2.7567, 0.1095, 1.6968),
        (1.5665, 0.1721, None),
        (1.9293, 0.2659, 1.84666),
        (8.9728, d14, None),
        (INF, 0.1721, None),  # 15
        (2.3868, 0.438, 1.58313),
        (-7.6694, d17, None),
        (2.4818, 0.0939, 1.84666),
        (1.2043, 0.4693, 1.51633),
        (-10.0064, 0.0235, None),  # 20
        (-55.3935, 0.2659, 1.60311),
        (-3.7088, 0.6258, None),
        (INF, 0.7822, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5521758A/example-1")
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
