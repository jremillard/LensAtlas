"""Zoom lens, 6 elements, 39.6 to 120.08 mm, f/3.9 to 11.8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12
    1: (16.74, 8.19),
    2: (8.62, 33.46102),
    3: (3.23, 84.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.8016e-05, -2.5221e-07, 4.3574e-09, -3.9193e-11),
    4: (0.0, -1.8686e-05, 4.2045e-08, 6.2129e-09, -9.434e-11),
    8: (-3.3423, -1.7355e-05, 3.2906e-07, -8.9883e-09, 8.9295e-11),
    9: (69.958, 0.00013193, 1.1462e-06, -1.2949e-08, 1.2449e-10),
    10: (-399.41, -1.0776e-05, 2.3752e-06, -2.8387e-08, 1.8777e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (478.411, 2.5, 1.525),  # 1
        (-80.267, 0.9, None),
        (-25.519, 1.6, 1.583),
        (196.566, 4.5, None),
        (32.633, 3.5, 1.50137),  # 5
        (-32.288, 0.5, None),
        (-86.372, 2.5, 1.525),
        (-22.085, d8, None),
        (-82.716, 2.2, 1.525),
        (-84.163, 6.51, None),  # 10
        (-10.995, 1.5, 1.6968),
        (-26.869, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404562B1/example-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
