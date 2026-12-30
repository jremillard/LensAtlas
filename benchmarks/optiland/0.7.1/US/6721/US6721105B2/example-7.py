"""Zoom lens for a digital camera, 11 elements, 9.25 to 68.9997 mm, f/2.94 to 4.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d22
    1: (1.8289, 27.6563, 3.0203, 20.3805),
    2: (14.2396, 10.333, 1.3078, 29.6301),
    3: (24.8464, 1.3, 0.8819, 35.2213),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 2.0576e-05, -2.6745e-07, 2.1726e-09, -9.7494e-12),
    21: (2.5003, -0.0002503, 1.1452e-07, 1.5883e-08, -4.1833e-10),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (68.1699, 1.1, 1.84666),  # 1
        (36.9502, 4.15, 1.755),
        (424.3846, 0.1, None),
        (30.0615, 3.45, 1.497),
        (94.3228, d5, None),  # 5
        (120.6095, 0.95, 1.7725),
        (8.7031, 4.3, None),
        (-17.703, 0.8, 1.755),
        (39.6834, 0.1, None),
        (22.8115, 2.45, 1.84666),  # 10
        (-69.6974, d11, None),
        (INF, 0.5, None),
        (13.6547, 2.45, 1.497),
        (-44.0432, 0.1, None),
        (12.9956, 1.9, 1.48749),  # 15
        (26.1959, 2.75, None),
        (-21.9046, 0.8, 1.834),
        (50.0, d18, None),
        (-74.633, 0.8, 1.80518),
        (66.0712, 0.1, None),  # 20
        (27.883, 2.95, 1.56384),
        (-12.4848, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721105B2/example-7")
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
