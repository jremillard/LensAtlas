"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.8 to 2. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d18, d20
    1: (0.16, 2.57, 0.96, 1.25, 0.343904),
    2: (1.61, 1.12, 0.49, 1.72, 0.345921),
    3: (2.46, 0.27, 0.96, 1.25, 0.356249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (3.3764, -0.041581, -0.0028497, -0.017508, 0.0073576),
    18: (-1.0264, -0.010878, -0.0024844, -0.024351, 0.0016656),
}  # fmt: skip


def rows(d5, d11, d14, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (6.7015, 0.2692, 1.84666),  # 1
        (3.8647, 1.2885, 1.60311),
        (-115.3846, 0.0385, None),
        (3.0533, 0.6538, 1.6968),
        (7.7511, d5, None),  # 5
        (11.2059, 0.0926, 1.7725),
        (1.0798, 0.5128, None),
        (-3.0897, 0.0926, 1.6968),
        (1.6229, 0.2115, None),
        (2.0052, 0.2885, 1.84666),  # 10
        (6.913, d11, None),
        (INF, 0.2115, None),
        (2.8817, 0.4808, 1.58313),
        (-5.2215, d14, None),
        (2.7961, 0.0926, 1.84666),  # 15
        (1.3276, 0.0597, None),
        (1.5395, 0.7692, 1.58313),
        (-2.3654, d18, None),
        (INF, 1.0192, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-16")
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
