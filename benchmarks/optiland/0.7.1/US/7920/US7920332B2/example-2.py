"""Zoom lens, 9 elements, 1 to 5.65 mm, f/3.51 to 5.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d9, d12, d15, d17, d19
    1: (0.078, 1.58, 0.606, 0.929, 0.302, 0.274476),
    2: (1.047, 0.68, 0.843, 1.7, 0.194, 0.274105),
    3: (2.016, 0.036, 1.27, 1.918, 0.194, 0.271062),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.3279, -0.0327493, -0.148551),
    11: (-0.9846, -0.0975031, -0.0631318),
    12: (0.0, -0.0250704, 0.0),
    15: (0.0, 0.226151, 0.137797),
    16: (0.0, 0.000219957, 0.0380373),
}  # fmt: skip


def rows(d3, d9, d12, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (3.0714, 0.117, 1.92286),  # 1
        (1.8622, 0.688, 1.835),
        (11.8814, d3, None),
        (3.8787, 0.126, 1.883),
        (0.8935, 0.37, None),  # 5
        (-5.1604, 0.087, 1.755),
        (1.7476, 0.106, None),
        (1.6441, 0.186, 1.94595),
        (3.3666, d9, None),
        (INF, 0.408, None),  # 10
        (1.5001, 0.485, 1.59201),
        (-1.7442, d12, None),
        (-6.4928, 0.326, 1.883),
        (-0.716, 0.107, 1.7552),
        (2.5339, d15, None),  # 15
        (5.8347, 0.347, 1.618),
        (-2.6796, d17, None),
        (INF, 0.181, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7920332B2/example-2")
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
