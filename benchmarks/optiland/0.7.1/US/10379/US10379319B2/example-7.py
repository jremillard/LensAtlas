"""Zoom lens, 17 elements, 16.48 to 33.94 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (27.092, 2.0, 9.24, 4.528, 18.06664),
    2: (8.876, 6.293, 4.947, 17.433, 18.055043),
    3: (0.5, 9.74, 1.5, 29.874, 18.062464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 7.90218e-06, -3.67128e-09, 1.11425e-12, -3.22487e-16),
    2: (-0.9094, -1.10492e-05, 4.187e-08, -2.82799e-11, 8.48422e-14),
    4: (0.0, 2.06544e-05, 1.14896e-09, -9.32488e-11, 1.06908e-13),
    9: (0.0, -5.99537e-06, -8.64207e-09, 0.0, 0.0),
    14: (0.0, -5.24252e-06, 3.78138e-09, -1.26184e-11, -1.01048e-14),
    25: (0.0, 5.70046e-06, -3.5452e-09, 1.13461e-11, -1.2987e-13),
    29: (0.0, 2.14047e-06, -2.58918e-09, 4.54444e-11, -7.04486e-14),
    30: (0.0, 5.01764e-06, -9.55833e-09, 5.69307e-11, -7.79067e-14),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (193.58721, 2.0, 1.8208),  # 1
        (20.02145, 6.905, None),
        (90.01817, 2.0, 1.90043),
        (27.89307, 9.933, None),
        (-41.38646, 2.0, 1.49782),  # 5
        (388.04959, 0.15, None),
        (63.7812, 5.582, 2.001),
        (-140.47475, d8, None),
        (34.11887, 7.683, 1.58313),
        (-23.19093, 1.5, 1.65844),  # 10
        (-43.34847, 0.15, None),
        (-133.64479, 1.5, 1.51742),
        (43.43678, 7.348, None),
        (43.27875, 1.5, 1.79504),
        (26.75575, 9.166, 1.48749),  # 15
        (-21.47016, 1.5, 1.68893),
        (-29.83058, d17, None),
        (INF, 4.0, None),
        (-117.95737, 1.5, 1.744),
        (20.54277, 3.285, 1.80244),  # 20
        (54.89929, 1.0, None),
        (INF, d22, None),
        (32.72024, 9.645, 1.49782),
        (-23.86366, 1.5, 1.88202),
        (-34.86203, 0.15, None),  # 25
        (69.6243, 1.5, 1.90043),
        (18.05008, 9.02, 1.49782),
        (104.94552, d28, None),
        (-135.0, 4.71, 1.7725),
        (-48.92153, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10379319B2/example-7")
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
