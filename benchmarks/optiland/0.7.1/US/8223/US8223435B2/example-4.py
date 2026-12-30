"""Projection zoom lens, 16 elements, 1 to 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d16, d24, d30
    1: (0.554, 2.078, 0.139, 1.02, 0.02, 0.003636758),
    2: (0.243, 1.31, 0.935, 0.502, 0.821, -0.004587051),
    3: (0.186, 0.046, 1.263, 0.503, 1.813, -0.01728708),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (15.94258, -0.0080664, 0.220829, -0.110864, -0.0392618, 0.0606818, -0.00354785, -0.0169356, -0.0013112, 0.00948391, -0.0031099),
    2: (-9.1886, -0.00629397, 0.189092, -0.133392, 0.00592269, 0.00955112, 0.00256187, -0.00155805, -0.000426487, 0.00303065, -0.00184422),
    27: (0.0, 0.0, -0.241684, -0.0906829, 0.0480509, 0.0573358, -0.0117728, -0.057004, 0.0423772, 0.0, 0.0),
    28: (0.0, 0.0, -0.225678, -0.102322, 0.101576, 0.0466553, -0.0270768, -0.0339232, 0.0253492, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d16, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (-6.386, 0.258, 1.491),  # 1
        (-6.18, 0.072, None),
        (INF, 0.094, 1.8081),
        (3.963, 0.087, 1.5891),
        (1.312, 0.6, None),  # 5
        (-2.345, 0.078, 1.497),
        (3.54, d7, None),
        (3.914, 0.376, 1.5955),
        (-3.492, 0.01, None),
        (5.577, 0.136, 1.8052),  # 10
        (18.581, d11, None),
        (2.469, 0.187, 1.62),
        (-2.469, 0.054, 1.8052),
        (-5.604, d14, None),
        (-2.42, 0.049, 1.6204),  # 15
        (3.293, d16, None),
        (3.688, 0.056, 1.834),
        (1.445, 0.408, 1.497),
        (-1.445, 0.036, None),
        (-1.194, 0.073, 1.834),  # 20
        (7.187, 0.336, 1.497),
        (-1.626, 0.009, None),
        (7.038, 0.411, 1.497),
        (-1.724, d24, None),
        (-2.815, 0.198, 1.8052),  # 25
        (-1.837, 0.014, None),
        (-23.727, 0.165, 1.491),
        (101.544, 1.872, None),
        (INF, 1.69, 1.5163),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223435B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
