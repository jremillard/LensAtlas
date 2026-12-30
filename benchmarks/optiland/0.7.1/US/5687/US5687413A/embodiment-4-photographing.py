"""Zoom lens that shares its front with the viewfinder, 28.8 to 116.3 mm, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d17, d19, d23
    1: (1.4321, 21.369, 7.9972, 18.7033, 26.992),
    2: (11.5122, 10.6785, 6.6835, 29.3543, 26.992),
    3: (22.4004, 2.4752, 6.3593, 33.8205, 26.992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (1.5687, -3.9066e-05, -2.2909e-07, -9.204e-11, -1.2108e-11),
    18: (5.5404, -5.0437e-05, -1.2402e-07, -2.5021e-10, -6.8127e-12),
}  # fmt: skip


def rows(d5, d13, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (85.4456, 1.95, 1.80518),  # 1
        (43.4196, 5.5, 1.54771),
        (-213.7532, 0.1, None),
        (31.3075, 4.0, 1.48749),
        (122.1096, d5, None),  # 5
        (175.9715, 1.5, 1.816),
        (13.3064, 4.2, None),
        (-41.8832, 1.2, 1.741),
        (39.6186, 0.2, None),
        (22.5832, 4.0, 1.74077),  # 10
        (-25.938, 0.821, None),
        (-20.5061, 1.1, 1.7725),
        (-1236.8753, d13, None),
        (17.4722, 4.955, 1.55963),
        (-29.1089, 1.4, None),  # 15
        (-20.1868, 1.2, 1.78472),
        (-78.2748, d17, None),
        (-865.7039, 2.342, 1.48749),
        (-22.1048, d19, None),
        (-28.8007, 2.7, 1.53172),  # 20
        (-16.6629, 0.299, None),
        (-18.3409, 1.499, 1.804),
        (-44.2389, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687413A/embodiment-4-photographing")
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
