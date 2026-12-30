"""Zoom lens, 6 elements, 39.14 to 116.391 mm, f/4.63 to 10.81. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 3.629, 15.875, 8.71521),
    2: (5.22, 7.154, 7.413, 31.16191),
    3: (10.031, 9.533, 2.0, 69.138642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5467, 7.4795e-05, 2.8267e-07, -1.3292e-09, 2.033e-11),
    12: (-1.1771, 2.3389e-05, 1.1536e-07, -1.0179e-09, 1.0519e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-48.1609, 1.8, 1.78472),  # 1
        (-1306.4491, 0.15, None),
        (22.3751, 2.3, 1.51823),
        (75.4689, d4, None),
        (24.3055, 2.1, 1.6727),  # 5
        (85.6262, 0.9, None),
        (INF, d7, None),
        (-17.3624, 1.6, 1.78472),
        (-26.5734, 3.7951, None),
        (60.013, 3.8, 1.456),  # 10
        (-17.9309, d11, None),
        (-13.805, 1.9, 1.43875),
        (59.7273, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236522B1/example-8")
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
