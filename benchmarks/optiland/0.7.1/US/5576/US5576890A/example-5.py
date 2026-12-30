"""Zoom lens, 17 elements, 28.8 to 77.63 mm, f/2.8. Optiland 0.7.1.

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
    1: (44.57, 1.29, 10.32, 50.80695),
    2: (13.71, 11.29, 5.88, 55.61919),
    3: (1.67, 21.29, 1.44, 60.42137),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 7.15543e-07, -2.45904e-10, -1.41751e-13),
    8: (0.0, -3.12771e-07, 9.59892e-11, 0.0),
}  # fmt: skip


def rows(d7, d13, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (107.701, 2.2, 1.83481),  # 1
        (43.329, 16.0, None),
        (-663.644, 2.0, 1.83481),
        (35.965, 5.0, 1.84666),
        (96.556, 1.5, None),  # 5
        (56.255, 2.5, 1.84666),
        (62.609, d7, None),
        (78.988, 1.5, 1.84666),
        (39.104, 7.5, 1.713),
        (-85.722, 0.1, None),  # 10
        (41.699, 7.0, 1.7725),
        (-136.277, 1.5, 1.84666),
        (183.298, d13, None),
        (INF, 1.0, None),
        (413.138, 4.1, 1.84666),  # 15
        (-27.684, 1.1, 1.7725),
        (53.17, 2.8, None),
        (-32.983, 1.1, 1.83481),
        (-4847.456, d19, None),
        (-80.792, 1.2, 1.84666),  # 20
        (-461.613, 3.5, 1.713),
        (-36.396, 0.1, None),
        (45.586, 1.8, 1.76182),
        (37.053, 3.5, None),
        (-159.162, 2.5, 1.6968),  # 25
        (-56.467, 0.1, None),
        (95.167, 5.0, 1.713),
        (-47.606, 1.4, 1.84666),
        (-121.554, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-5")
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
