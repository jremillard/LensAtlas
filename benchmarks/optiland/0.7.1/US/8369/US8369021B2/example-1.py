"""Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.6 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (21.31135, 10.96792, 5.116193),
    2: (8.63141, 18.43769, 5.115938),
    3: (1.08108, 31.15218, 5.115368),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.7882, -1.2931e-05, 7.9952e-08, -6.2738e-11, -6.5001e-13),
    2: (-0.6956, 5.7311e-05, 3.7193e-07, 1.8325e-09, 3.4466e-11),
    15: (-154.5916, 4.176e-05, 4.396e-06, -1.8593e-08, -2.2389e-10),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (25.5785, 1.3, 1.85135),  # 1
        (8.0567, 5.7929, None),
        (-91.457, 1.0, 1.618),
        (39.4179, 1.185, None),
        (19.9537, 2.4, 1.84666),  # 5
        (62.1323, d6, None),
        (13.4068, 1.594, 1.6968),
        (57.0304, 1.0, None),
        (INF, 1.0, None),
        (12.7614, 2.0, 1.603),  # 10
        (-76.8213, 1.0, 1.90366),
        (20.9431, 3.7407, None),
        (26.3626, 3.0, 1.49782),
        (-14.2354, 1.0, 1.8061),
        (-51.9777, d15, None),  # 15
        (INF, 3.5, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369021B2/example-1")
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
