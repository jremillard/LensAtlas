"""Zoom lens, 11 elements, 28.962 to 135.278 mm, f/4.35 to 7.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d22
    1: (0.969, 21.519, 8.877, 40.790611),
    2: (17.678, 9.027, 3.958, 61.335587),
    3: (40.936, 1.075, 1.053, 76.467921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.8425e-06, 6.947e-09, 1.0087e-10, -7.678e-13),
    22: (0.0, 2.5343e-05, 1.0044e-07, -4.784e-10, 2.0039e-12),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (258.674, 2.7, 1.80518),  # 1
        (85.414, 6.8, 1.48749),
        (-202.153, 0.25, None),
        (56.462, 4.8, 1.741),
        (136.342, d5, None),  # 5
        (137.91, 1.75, 1.7725),
        (17.001, 5.35, None),
        (-30.223, 1.7, 1.72916),
        (38.674, 0.35, None),
        (35.083, 3.25, 1.84666),  # 10
        (-92.849, d11, None),
        (INF, 1.0, None),
        (36.018, 2.8, 1.48749),
        (-89.051, 0.25, None),
        (31.126, 2.8, 1.48749),  # 15
        (530.196, 1.0, None),
        (-40.014, 1.54, 1.84666),
        (438.423, d18, None),
        (31.221, 4.2, 1.56384),
        (-48.822, 11.5, None),  # 20
        (-42.255, 1.7, 1.79952),
        (-87.963, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-2")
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
