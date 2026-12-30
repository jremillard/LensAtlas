"""Zoom lens, 13 elements, 4.28 to 155.93 mm, f/3.5 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d24, d26
    1: (0.78, 30.35, 8.46, 2.31, 4.99, 6.92, 0.992218),
    2: (15.31, 9.97, 1.0, 8.73, 5.76, 11.36, 0.999287),
    3: (57.64, 0.67, 0.51, 12.04, 16.95, 3.46, 1.004977),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.242569, -1.78992e-05, 2.26841e-06, -3.93121e-08, 2.62605e-10),
    14: (118.875, 0.000172065, 2.637e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (101.345, 1.3, 1.8061),  # 1
        (44.493, 4.42, 1.497),
        (-662.408, 0.18, None),
        (43.94, 3.37, 1.60311),
        (226.909, d5, None),  # 5
        (109.716, 0.7, 1.83481),
        (8.246, 4.77, None),
        (-30.746, 0.55, 1.7725),
        (26.068, 0.2, None),
        (16.39, 2.03, 1.92286),  # 10
        (80.095, d11, None),
        (INF, d12, None),
        (9.541, 2.97, 1.55332),
        (-71.659, 2.11, None),
        (26.228, 0.55, 1.64769),  # 15
        (8.806, 0.28, None),
        (12.44, 0.5, 1.84666),
        (9.693, 1.95, 1.51633),
        (-29.718, d19, None),
        (-64.279, 0.7, 1.48749),  # 20
        (13.344, d21, None),
        (17.732, 3.16, 1.83481),
        (-23.651, 0.45, 1.94595),
        (-74.771, d24, None),
        (INF, 0.6, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110275B2/example-2")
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
