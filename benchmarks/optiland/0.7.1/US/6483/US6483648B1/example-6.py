"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.97 to 4.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d11, d14, d16, d21
    1: (1.2, 23.4, 2.599, 21.882, 33.267866),
    2: (21.354, 8.452, 11.782, 14.642, 45.348386),
    3: (33.39, 1.122, 38.777, 1.9, 43.632269),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.1081e-05, -3.3915e-08, 1.7112e-10, 0.0),
    8: (0.0, -3.6433e-05, -1.6965e-07, -3.4629e-10, 9.9705e-12),
    13: (0.0, -2.7823e-05, -4.7812e-08, 3.743e-10, -3.5612e-12),
    20: (0.0, 7.65e-06, -1.6751e-08, 5.3713e-11, -6.4434e-15),
    21: (0.0, 1.9595e-05, -2.0028e-08, 4.6375e-11, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (88.508, 1.5, 1.84666),  # 1
        (46.109, 8.6, 1.60311),
        (-437.067, 1.14, None),
        (38.017, 5.0, 1.497),
        (152.472, d5, None),  # 5
        (-175.257, 0.85, 1.7725),
        (17.553, 5.848, None),
        (-27.666, 0.8, 1.801),
        (30.014, 5.678, 1.84666),
        (-12.706, 0.8, 1.801),  # 10
        (126.853, d11, None),
        (INF, 0.85, None),
        (20.21, 3.75, 1.48749),
        (-29.53, d14, None),
        (-50.5, 0.8, 1.7859),  # 15
        (154.049, d16, None),
        (34.452, 6.197, 1.497),
        (-27.657, 0.7, 1.80518),
        (-90.725, 1.09, None),
        (49.917, 2.821, 1.62299),  # 20
        (-141.675, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-6")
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
