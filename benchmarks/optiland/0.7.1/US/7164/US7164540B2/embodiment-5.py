"""Zoom lens, 9 elements, 28.50 to 138.00 mm, f/5.3 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.8, 3.3, 11.75, 8.288348),
    2: (9.99, 3.0, 3.44, 39.698884),
    3: (15.8, 0.3, 3.48, 65.758844),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.3464e-05, 4.2469e-07, -5.041e-09),
    10: (0.0, 0.00015477, 9.8126e-07, -1.0973e-08),
    13: (0.0, 6.2569e-05, 9.761e-07, 8.106e-09),
    14: (0.0, -1.9172e-05, 1.2386e-06, 6.0275e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-32.696, 1.1, 1.84666),  # 1
        (-56.953, 0.1, None),
        (36.288, 2.9, 1.58913),
        (-57.074, d4, None),
        (-16.922, 1.0, 1.804),  # 5
        (10.343, 2.98, 1.78472),
        (40.454, d7, None),
        (10.875, 1.0, 1.84666),
        (7.647, 3.7, 1.58913),
        (-101.328, 0.2, None),  # 10
        (51.984, 2.36, 1.51633),
        (-21.403, d12, None),
        (-96.239, 2.71, 1.60585),
        (-22.327, 3.22, None),
        (-9.69, 1.3, 1.72916),  # 15
        (8650.45, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7164540B2/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
