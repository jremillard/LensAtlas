"""Zoom lens, 6 elements, 35 to 70 mm, f/4.6 to 6.66. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12
    1: (30.459, 38.171762),
    2: (14.417, 47.96688),
    3: (3.078, 61.813683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1801, -2.2312e-06, 2.8316e-09, -3.4474e-11, 0.0),
    6: (0.0, -2.9867e-06, 8.8538e-09, -2.689e-10, 2.519e-12),
    11: (0.0, -5.4593e-05, -2.1302e-07, -1.8024e-09, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (160.745, 1.8, 1.788),  # 1
        (20.24, 8.0, None),
        (29.701, 4.5, 1.78472),
        (54.092, d4, None),
        (INF, 1.0, None),  # 5
        (17.689, 5.85, 1.62041),
        (-35.891, 1.8, 1.76182),
        (134.783, 3.12, None),
        (62.703, 7.87, 1.60323),
        (-174.829, 4.43, None),  # 10
        (-26.45, 1.8, 1.72916),
        (-85.963, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-18")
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
