"""Zoom lens, 6 elements, 5.92 to 11.85 mm, f/2.62 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d14, d16
    1: (6.18, 3.24, 1.0, 0.601819),
    2: (4.27, 1.65, 4.49, 0.60869),
    3: (0.5, 0.49, 9.44, 0.582917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.45148, -0.000103381, 1.84803e-05, -1.44811e-06, 3.64019e-08),
    11: (-6.2693, -0.000807681, -0.000645572, -0.00010887, -2.14301e-05),
    12: (2.14224, 0.00116212, -0.000593987, 7.89318e-06, -1.3765e-05),
    14: (2.20048, -0.00268794, -0.000197216, 7.61739e-05, -9.79035e-06),
}  # fmt: skip


def rows(d5, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (14.211, 0.8, 1.696797),  # 1
        (6.127, 2.5, None),
        (INF, 7.5, 1.49171),
        (INF, 1.0, 1.49171),
        (-14.152, d5, None),  # 5
        (INF, 0.7, None),
        (4.089, 1.7, 1.51633),
        (4.539, 0.3, None),
        (15.349, 2.5, 1.84666),
        (6.833, 0.47, None),  # 10
        (5.404, 1.8, 1.583126),
        (-5.275, d12, None),
        (54.937, 0.8, 1.806098),
        (5.259, d14, None),
        (INF, 0.6, 1.806098),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-8")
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
