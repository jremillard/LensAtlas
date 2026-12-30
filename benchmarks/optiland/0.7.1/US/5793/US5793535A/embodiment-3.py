"""Zoom lens, 11 elements, 39.3 to 165 mm, f/4.5 to 12.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d19
    1: (3.55, 16.39, 9.245686),
    2: (21.02, 5.63, 48.420878),
    3: (26.71, 2.3, 82.862011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 5.0045e-05, -5.3557e-08, 1.0787e-09),
    15: (0.0, 3.5233e-05, -2.9181e-08, 9.7271e-10),
}  # fmt: skip


def rows(d5, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-30.94, 1.5, 1.7432),  # 1
        (50.847, 4.31, 1.48749),
        (-23.293, 0.1, None),
        (30.306, 2.89, 1.48749),
        (-324.945, d5, None),  # 5
        (-15.058, 1.5, 1.83481),
        (14.343, 2.77, 1.84666),
        (93.709, 0.1, None),
        (20.854, 2.6, 1.84666),
        (12.629, 2.58, 1.60311),  # 10
        (-34.566, 0.1, None),
        (89.002, 2.7, 1.58913),
        (-18.497, 1.0, None),
        (INF, d14, None),
        (-49.283, 2.02, 1.58547),  # 15
        (-27.261, 5.03, None),
        (-13.55, 1.5, 1.804),
        (52.581, 2.5, 1.80518),
        (-374.546, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793535A/embodiment-3")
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
