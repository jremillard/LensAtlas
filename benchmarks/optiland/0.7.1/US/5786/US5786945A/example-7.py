"""Zoom lens, 5 elements, 38.57 to 69.58 mm, f/5.6 to 10.09. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11
    1: (13.619, 6.529349),
    2: (6.808, 21.002017),
    3: (1.582, 41.036512),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.0805e-05, -6.7642e-07, -7.4438e-09, -5.5893e-11),
    8: (0.0, 3.2131e-05, 4.815e-07, -3.6242e-09, 2.4886e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (21.6033, 2.3741, 1.51633),  # 1
        (63.5331, 0.2, None),
        (13.5809, 1.1727, 1.71736),
        (9.6274, 4.592, None),
        (-60.2607, 8.4198, 1.48749),  # 5
        (-11.4005, 1.0, None),
        (INF, d7, None),
        (-52.7977, 1.5739, 1.60311),
        (-55.0, 8.3789, None),
        (-11.0544, 1.7399, 1.51633),  # 10
        (-30.1186, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786945A/example-7")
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
