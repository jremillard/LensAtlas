"""Zoom lens, 12 elements, 28.97 to 135.291 mm, f/4.92 to 7.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 18.314, 10.37, 37.851258),
    2: (15.825, 8.014, 4.353, 59.182873),
    3: (35.41, 1.069, 1.439, 74.287526),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -2.8223e-05, -1.0444e-07, 7.2762e-10, -4.0745e-12),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (214.871, 2.7, 1.80518),  # 1
        (65.661, 6.55, 1.48749),
        (-195.522, 0.2, None),
        (47.433, 4.75, 1.65844),
        (160.735, d5, None),  # 5
        (348.794, 1.6, 1.7725),
        (16.32, 4.176, None),
        (-64.926, 1.55, 1.72916),
        (32.049, 0.2, None),
        (25.457, 3.45, 1.84666),  # 10
        (-157.386, 0.9, None),
        (-36.496, 1.35, 1.7725),
        (-124.523, d13, None),
        (INF, 1.0, None),
        (41.115, 2.8, 1.48749),  # 15
        (-48.637, 0.2, None),
        (27.28, 2.8, 1.48749),
        (-2484.952, 3.452, None),
        (-37.485, 1.54, 1.80809),
        (-613.074, d20, None),  # 20
        (32.893, 4.9, 1.51633),
        (-44.37, 7.113, None),
        (2810.285, 1.7, 1.75512),
        (56.573, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-12")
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
