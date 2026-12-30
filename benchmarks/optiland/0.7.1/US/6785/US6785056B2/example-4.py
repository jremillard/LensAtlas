"""Zoom lens, 7 elements, 4.52161 to 12.89602 mm, f/2.5234 to 4.5401. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.08487, 2.0, 1.2),
    2: (4.78144, 8.61349, 0.6),
    3: (1.5, 14.24568, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00066705, 1.8556e-05, -5.2741e-07),
    6: (0.0, -0.00056147, 1.958e-05, -2.9306e-06),
    13: (0.0, -0.00097948, 4.3215e-05, -2.2531e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-90.526, 0.7, 1.6935),  # 1
        (6.9963, 2.4, None),
        (15.5562, 1.6, 1.84666),
        (35.457, d4, None),
        (INF, 1.2, None),  # 5
        (6.8717, 1.7, 1.8061),
        (-32.7562, 0.2, None),
        (10.9848, 1.5, 1.7725),
        (-57.7545, 0.6, 1.84666),
        (4.8088, d10, None),  # 10
        (-23.4086, 1.5, 1.48749),
        (-9.0966, d12, None),
        (9.0801, 1.5, 1.58913),
        (50.0, 0.5, None),
        (INF, 1.6, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2048, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785056B2/example-4")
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
