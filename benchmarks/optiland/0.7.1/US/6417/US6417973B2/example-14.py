"""Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.596 to 4.535. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d15, d20
    1: (11.49994, 2.53628, 0.92173, 1.20936),
    2: (3.44847, 7.27553, 1.87176, 1.210296),
    3: (1.5, 14.45109, 0.98646, 1.207012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00040112, 2.0947e-05, -1.4672e-06),
    13: (0.0, 0.0022371, 5.3785e-05, 8.2914e-06),
}  # fmt: skip


def rows(d6, d13, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (12.0734, 0.7, 1.7859),  # 1
        (5.1454, 1.8, None),
        (32.6348, 0.7, 1.7859),
        (7.1978, 0.8, None),
        (7.2194, 1.8, 1.84666),  # 5
        (17.2322, d6, None),
        (INF, 1.2, None),
        (5.5218, 3.0, 1.7725),
        (-14.5871, 0.2, None),
        (-10.6445, 0.7, 1.84666),  # 10
        (16.3389, 0.7, None),
        (18.1849, 1.6, 1.6935),
        (36.193, d13, None),
        (14.421, 1.8, 1.60311),
        (-33.5831, d15, None),  # 15
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417973B2/example-14")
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
