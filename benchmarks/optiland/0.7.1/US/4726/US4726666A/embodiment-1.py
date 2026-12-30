"""Zoom lens, 8 elements, 36.22 to 68.38 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (31.43, 38.561048),
    2: (13.0, 46.956261),
    3: (0.8, 57.44247),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (11.913, -5.34554e-06, 1.29474e-07, 4.79449e-09, -2.38673e-11, -1.51968e-12),
    16: (-10.3895, 1.45718e-05, 2.65472e-07, -2.35655e-09, 2.41081e-10, -3.72472e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (106.815, 1.4, 1.72342),  # 1
        (25.457, 3.8, None),
        (77.143, 1.4, 1.8061),
        (37.32, 3.84, None),
        (32.607, 3.35, 1.80518),  # 5
        (81.207, d6, None),
        (17.614, 4.4, 1.60311),
        (340.552, 2.6, None),
        (16.306, 2.15, 1.60311),
        (27.182, 1.26, None),  # 10
        (INF, 2.61, 1.80518),
        (13.395, 1.81, None),
        (18.812, 2.2, 1.72825),
        (79.989, 2.32, None),
        (-39.999, 1.5, 1.492),  # 15
        (-46.261, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-1")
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
