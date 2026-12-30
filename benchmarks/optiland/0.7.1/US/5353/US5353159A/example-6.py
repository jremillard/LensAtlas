"""Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.38 to 7.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.5, 12.226, 6.999004),
    2: (8.445, 7.281, 19.381517),
    3: (12.226, 3.5, 36.108099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.1893e-05, -1.4637e-07, 3.9041e-09, -4.1057e-11),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.8059, 1.4347, 1.80518),  # 1
        (12.0223, 2.1074, 1.48749),
        (19.2144, d3, None),
        (INF, 1.8, None),
        (-11.0194, 1.0, 1.58913),  # 5
        (-31.5905, 1.9743, None),
        (243.9211, 2.314, 1.6398),
        (-19.4003, 0.4429, None),
        (41.3266, 1.0004, 1.80518),
        (15.7095, 3.9784, 1.60729),  # 10
        (-27.122, d11, None),
        (-18.1028, 2.2001, 1.6398),
        (-15.0688, 0.2, None),
        (-50.2245, 1.4, 1.7725),
        (-500.0, 5.0002, None),  # 15
        (-15.3428, 1.7, 1.72916),
        (-41.7113, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353159A/example-6")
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
