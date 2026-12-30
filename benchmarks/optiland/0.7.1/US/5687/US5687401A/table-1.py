"""Zoom lens, 8 elements, 39.141 to 111.544 mm, f/4 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d12, d16
    1: (1.496, 7.367, 19.365, 7.0),
    2: (16.681, 2.351, 9.195, 25.668),
    3: (25.231, 1.407, 1.59, 57.369),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (60.425, -0.0002833, 1.641e-06, -3.526e-08, 1.648e-10),
    10: (-52.774, -5.498e-05, 3.943e-08, 4.39e-09, -1.532e-11),
    13: (0.901, -1.901e-06, 5.466e-08, 3.297e-10, -4.127e-12),
    14: (1.302, -4.423e-06, -1.032e-08, 1.083e-09, -5.274e-12),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (32.147, 1.0, 1.6727),  # 1
        (19.742, 0.477, None),
        (19.636, 3.425, 1.6968),
        (54.266, d4, None),
        (106.585, 0.8, 1.84002),  # 5
        (9.691, 3.933, 1.83271),
        (50.012, d7, None),
        (INF, 3.1, None),
        (-60.903, 2.364, 1.80518),
        (35.676, 0.1, None),  # 10
        (42.546, 7.0, 1.62299),
        (-12.395, d12, None),
        (-42.412, 3.529, 1.80518),
        (-24.2, 2.48, None),
        (-16.641, 1.5, 1.6968),  # 15
        (160.352, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687401A/table-1")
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
