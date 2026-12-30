"""Compact camera zoom lens with switching groups, 25-97 mm, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (2.3, 9.77, 8.0),
    2: (2.3, 3.36, 34.84),
    3: (0.3, 4.24, 44.92),
    4: (0.3, 2.76, 69.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.00010648, 8.258e-07, -9.001e-09),
    8: (0.0, 6.5203e-05, 3.0381e-06, -1.3148e-08),
    9: (0.0, 9.5206e-06, 2.4029e-06, -5.016e-09),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-11.902, 1.0, 1.72916),  # 1
        (-80.558, d2, None),
        (17.73, 3.3, 1.58144),
        (-10.462, 1.0, 1.84666),
        (-34.053, 0.1, None),  # 5
        (52.116, 2.5, 1.6935),
        (-14.943, d7, None),
        (-42.648, 2.5, 1.80518),
        (-21.025, 3.27, None),
        (-9.2, 1.4, 1.7725),  # 10
        (-136.558, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6885507B2/embodiment-2")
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
