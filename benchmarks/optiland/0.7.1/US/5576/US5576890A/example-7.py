"""Zoom lens, 17 elements, 28.8 to 77.4 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d19, d29
    1: (44.55, 1.78, 10.59, 50.270166),
    2: (13.81, 11.78, 6.14, 55.07642),
    3: (1.79, 21.78, 1.7, 59.886358),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 5.78991e-07, -4.6221e-11, 1.60066e-14),
    13: (0.0, 3.56175e-07, -1.61754e-11, 1.481666e-13),
}  # fmt: skip


def rows(d7, d13, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (112.318, 2.2, 1.83481),  # 1
        (43.56, 16.0, None),
        (-1512.328, 2.0, 1.83481),
        (35.617, 5.0, 1.84666),
        (88.28, 1.5, None),  # 5
        (53.563, 2.5, 1.84666),
        (60.304, d7, None),
        (79.55, 1.5, 1.84666),
        (39.269, 7.5, 1.713),
        (-88.346, 0.1, None),  # 10
        (41.335, 7.0, 1.7725),
        (-147.232, 1.5, 1.84666),
        (188.635, d13, None),
        (INF, 1.0, None),
        (662.981, 4.1, 1.84666),  # 15
        (-26.757, 1.1, 1.7725),
        (55.441, 2.8, None),
        (-33.069, 1.1, 1.83481),
        (-7905.451, d19, None),
        (-83.147, 1.2, 1.84666),  # 20
        (883.745, 3.5, 1.713),
        (-36.241, 0.1, None),
        (45.804, 1.8, 1.76182),
        (37.229, 3.5, None),
        (-182.28, 2.5, 1.6968),  # 25
        (-57.812, 0.1, None),
        (87.431, 5.0, 1.713),
        (-56.322, 1.4, 1.84666),
        (-149.333, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-7")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
