"""Zoom lens, 8 elements, 36.2 to 101.15 mm, f/4.65 to 6.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.058, 13.996, 6.999654),
    2: (14.945, 7.039, 23.33177),
    3: (20.342, 2.0, 51.730461),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 6.5747e-05, 3.9772e-07, -1.2752e-08, 1.9109e-10),
    12: (0.0, 2.789e-05, 1.1959e-07, -6.6367e-10, 7.006e-12),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.2975, 1.5, 1.80518),  # 1
        (17.2668, 0.15, None),
        (16.7868, 3.2, 1.6968),
        (33.9222, d4, None),
        (-22.8567, 1.5503, 1.8044),  # 5
        (18.1948, 2.0135, 1.84666),
        (-1742.5579, 1.0116, None),
        (INF, 2.0791, None),
        (15.0662, 2.6965, 1.80518),
        (8.8128, 6.0, 1.617),  # 10
        (-23.051, d11, None),
        (-18.211, 3.0, 1.84666),
        (-14.4999, 2.0442, None),
        (-12.3395, 1.4, 1.6968),
        (-355.1925, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272566A/example-2")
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
