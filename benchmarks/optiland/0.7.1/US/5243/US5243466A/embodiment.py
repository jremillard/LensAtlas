"""Zoom lens, 7 elements, 35 to 90 mm, f/3.5 to 7.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (12.59, 8.17),
    2: (6.68, 27.1),
    3: (3.0, 57.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-5.5128, 0.0, 0.0, 0.0, 0.0),
    7: (-3.39188, 1.3928e-05, -9.107e-09, 3.2802e-09, -2.1107e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-21.876, 2.7, 1.6228),  # 1
        (-12.42, 1.5, 1.834),
        (-172.973, 1.69, None),
        (21.321, 2.88, 1.61272),
        (INF, 3.46, None),  # 5
        (26.256, 3.64, 1.4917),
        (-22.154, 1.0, None),
        (INF, d8, None),
        (INF, 3.28, 1.49831),
        (-21.441, 0.99, None),  # 10
        (-43.003, 1.5, 1.7725),
        (107.695, 4.23, None),
        (-12.833, 2.0, 1.7725),
        (-52.819, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5243466A/embodiment")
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
