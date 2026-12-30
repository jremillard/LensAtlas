"""Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.8 to 8.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d19
    1: (4.879, 13.691, 8.75286),
    2: (11.448, 7.122, 26.806746),
    3: (16.19, 2.38, 55.018408),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.0691e-05, -9.6184e-09, 5.2437e-09),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (98.877, 1.2, 1.80518),  # 1
        (52.069, 0.15, None),
        (22.639, 2.69, 1.48749),
        (653.18, d4, None),
        (INF, 2.1, None),  # 5
        (-12.545, 1.2, 1.7725),
        (67.887, 3.63, 1.76182),
        (-14.642, 0.6, None),
        (86.573, 2.27, 1.55963),
        (-18.171, 0.8, None),  # 10
        (-12.988, 1.2, 1.80518),
        (50.062, 4.42, 1.6968),
        (-13.39, d13, None),
        (-33.593, 3.15, 1.84666),
        (-17.88, 1.08, None),  # 15
        (-17.516, 1.54, 1.7725),
        (-404.463, 2.55, None),
        (-28.907, 1.85, 1.6968),
        (-133.993, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166828A/embodiment-6")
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
