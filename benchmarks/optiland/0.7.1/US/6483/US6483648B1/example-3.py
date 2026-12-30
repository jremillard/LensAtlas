"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.673 to 4.392. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d12, d15, d17, d22
    1: (1.2, 23.4, 1.634, 22.958, 34.751),
    2: (21.15, 8.306, 11.062, 15.281, 47.054),
    3: (33.259, 1.122, 38.777, 1.9, 45.988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.065e-05, -3.5562e-09, 1.0752e-10, 0.0),
    8: (0.0, -2.7627e-05, -1.3305e-07, -2.4215e-10, 9.0912e-12),
    14: (0.0, -2.5925e-05, -4.5685e-08, 4.1569e-10, -3.7206e-12),
    21: (0.0, 7.8335e-06, -2.1504e-08, 1.1794e-10, -6.0983e-15),
    22: (0.0, 1.8613e-05, -2.3916e-08, 1.1243e-10, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (89.318, 1.5, 1.84666),  # 1
        (45.943, 8.6, 1.60311),
        (-421.79, 0.1, None),
        (38.485, 5.0, 1.497),
        (159.848, d5, None),  # 5
        (-1925.623, 0.85, 1.7725),
        (18.057, 5.976, None),
        (-27.494, 0.8, 1.762),
        (26.944, 0.222, None),
        (29.107, 5.678, 1.84666),  # 10
        (-14.567, 0.85, 1.801),
        (81.707, d12, None),
        (INF, 0.85, None),
        (20.47, 3.75, 1.48749),
        (-30.742, d15, None),  # 15
        (-50.5, 0.85, 1.7859),
        (179.821, d17, None),
        (37.947, 6.017, 1.497),
        (-27.466, 0.7, 1.80518),
        (-78.435, 0.1, None),  # 20
        (54.447, 2.974, 1.60311),
        (-106.59, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-3")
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
