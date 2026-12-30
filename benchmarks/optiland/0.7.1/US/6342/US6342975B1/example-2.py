"""Zoom lens, 7 elements, 38.898 to 155.098 mm, f/4.59 to 13.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (0.5, 14.4267, 8.177011),
    2: (6.6003, 7.0558, 33.770061),
    3: (10.4506, 2.5154, 82.40651),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00027665, -2.7632e-06, 2.8716e-08, -3.3721e-11),
    2: (0.0, -0.00027828, -4.5341e-06, 4.2504e-08, 4.0492e-10),
    3: (0.0, 8.8737e-05, -2.2425e-06, -3.3979e-08, 1.1953e-09),
    8: (0.0, 0.00019698, 2.3291e-06, -6.7778e-08, 1.336e-09),
    12: (0.0, 0.00011832, 1.0267e-06, -4.302e-08, 7.3191e-11),
    13: (0.0, 6.8366e-05, 3.3461e-06, -4.0992e-08, 2.9125e-10),
    14: (0.0, 5.794e-05, 4.0272e-06, -5.2717e-08, 3.6941e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (22.0505, 2.253, 1.72916),  # 1
        (19.6191, 0.5541, None),
        (46.9047, 2.7, 1.497),
        (-26.7657, d4, None),
        (-28.1703, 0.44, 1.762),  # 5
        (16.0985, 0.1, None),
        (11.5619, 3.5455, 1.6393),
        (-238.6297, 1.2367, None),
        (INF, 0.9307, None),
        (-109.3895, 1.65, 1.48749),  # 10
        (-11.8348, d11, None),
        (-9.8876, 4.2726, 1.84666),
        (-10.1416, 0.155, None),
        (-10.061, 0.8, 1.618),
        (-145.2519, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342975B1/example-2")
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
