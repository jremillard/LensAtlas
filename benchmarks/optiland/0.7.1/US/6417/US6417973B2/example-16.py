"""Zoom lens, 7 elements, 4.503 to 12.9 mm, f/2.409 to 4.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (13.28426, 2.53628, 0.92173, 1.208916),
    2: (3.9656, 7.0977, 1.54147, 1.208198),
    3: (1.5, 13.37693, 0.98679, 1.207794),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00026043, 1.748e-05, -8.2296e-07),
    8: (0.0, 0.00046735, 5.7258e-06, 3.2901e-06),
    12: (0.0, 0.0037339, -3.6398e-05, 4.5323e-05),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (10.6805, 0.7, 1.8061),  # 1
        (5.3858, 2.0, None),
        (53.1437, 0.7, 1.7725),
        (9.7714, 0.6, None),
        (7.5402, 1.8, 1.84666),  # 5
        (14.1942, d6, None),
        (INF, 1.2, None),
        (4.9282, 2.5, 1.8061),
        (-97.2877, 0.2, None),
        (-10.3515, 0.7, 1.84666),  # 10
        (9.5288, 2.0, 1.6935),
        (486.8769, d12, None),
        (19.373, 1.8, 1.60311),
        (-15.6402, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417973B2/example-16")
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
