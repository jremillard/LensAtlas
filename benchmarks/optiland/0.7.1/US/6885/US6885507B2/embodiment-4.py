"""Compact camera zoom lens with switching groups, 25-107 mm, embodiment 4. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d12
    1: (2.7, 10.9, 8.5),
    2: (2.7, 3.67, 36.35),
    3: (0.3, 4.56, 46.97),
    4: (0.3, 2.5, 81.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.00011393, -2.6409e-07, 3.2823e-09),
    9: (0.0, 7.3887e-05, 6.38e-07, 3.3953e-09),
    10: (0.0, -2.1592e-05, 1.7608e-06, -1.4779e-08),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-15.829, 1.4, 1.883),  # 1
        (22.985, 3.1, 1.78472),
        (-70.081, d3, None),
        (13.854, 3.66, 1.48749),
        (-13.854, 1.1, 1.84666),  # 5
        (-75.178, 0.1, None),
        (33.257, 2.82, 1.72752),
        (-19.476, d8, None),
        (-393.927, 2.66, 1.58547),
        (-20.02, 3.03, None),  # 10
        (-9.428, 1.4, 1.7725),
        (253.774, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6885507B2/embodiment-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
