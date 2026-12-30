"""Zoom lens, 7 elements, 36 to 68 mm, f/4.82 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14
    1: (22.241, 27.520073),
    2: (11.67, 35.46821),
    3: (4.001, 46.359806),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.5258e-06, 9.5586e-09, -1.4887e-10, 0.0),
    6: (0.0, -3.1976e-05, -4.7847e-08, -3.2988e-09, 2.5768e-11),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (93.067, 1.5, 1.7725),  # 1
        (17.345, 4.8, None),
        (20.258, 2.9, 1.80518),
        (29.896, d4, None),
        (INF, 1.0, None),  # 5
        (12.032, 4.33, 1.48749),
        (-40.749, 1.62, None),
        (-22.492, 1.2, 1.80518),
        (59.885, 2.14, 1.56444),
        (-28.101, 3.6, None),  # 10
        (-210.785, 2.49, 1.84666),
        (-36.981, 7.64, None),
        (-8.94, 1.5, 1.72916),
        (-17.483, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5339195A/example-5")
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
