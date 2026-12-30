"""Zoom lens, 12 elements, 14.55 to 140.01 mm, f/3.67 to 4.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (0.778, 28.15, 7.647, 8.506, 27.003803),
    2: (25.83, 10.799, 12.713, 4.515, 41.97059),
    3: (41.824, 0.1, 20.0, 1.068, 52.136703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.86e-06, 1.8443e-08, 3.8163e-11, 0.0),
    8: (0.0, 4.7757e-06, -4.2943e-08, -9.0332e-10, 5.7484e-12),
    15: (0.0, -2.4127e-05, -5.6179e-08, 1.9592e-09, -1.7954e-11),
    22: (0.0, -4.2522e-07, -7.5812e-09, 4.7213e-11, 1.3999e-13),
    23: (0.0, 1.2987e-05, -5.1984e-10, 1.2972e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (91.054, 1.5, 1.84666),  # 1
        (54.532, 8.6, 1.60311),
        (-661.853, 0.1, None),
        (46.573, 5.0, 1.497),
        (142.871, d5, None),  # 5
        (95.771, 0.85, 1.801),
        (15.11, 6.363, None),
        (-35.351, 0.85, 1.744),
        (18.436, 0.1, None),
        (18.41, 4.7, 1.84666),  # 10
        (-41.901, 1.51, None),
        (-19.59, 0.75, 1.741),
        (-80.542, d13, None),
        (INF, 0.282, None),
        (24.082, 3.75, 1.48749),  # 15
        (-35.766, d16, None),
        (-51.102, 0.75, 1.7725),
        (81.248, d18, None),
        (68.833, 4.215, 1.497),
        (-14.308, 0.6, 1.80518),  # 20
        (-20.792, 14.798, None),
        (19.914, 1.972, 1.60311),
        (30.732, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-11")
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
