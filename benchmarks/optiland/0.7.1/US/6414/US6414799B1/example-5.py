"""Zoom lens, 17 elements, 9.1 to 36 mm, f/2.04 to 2.599. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.0, 28.776, 12.684, 7.079, 1.5, 1.29),
    2: (18.485, 11.291, 10.109, 6.944, 4.21, 1.29),
    3: (28.276, 1.5, 1.5, 11.499, 8.264, 1.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.2364e-05, -1.4056e-08, -5.713e-11, 0.0),
    14: (0.0, -5.5129e-06, 6.5311e-09, 5.0873e-11, 6.355e-13),
    25: (0.0, -1.1733e-05, -6.9855e-10, -1.0064e-10, 2.3018e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (58.8001, 2.5, 1.84666),  # 1
        (40.6745, 7.4149, 1.618),
        (143.8004, 0.15, None),
        (49.8669, 5.5102, 1.60311),
        (149.0443, d5, None),  # 5
        (94.2557, 1.9, 1.7725),
        (12.6362, 6.4931, None),
        (-58.7764, 1.2804, 1.68893),
        (33.0926, 2.9913, None),
        (68.397, 1.3, 1.48749),  # 10
        (24.101, 4.1942, 1.84666),
        (INF, d12, None),
        (INF, d13, None),
        (51.3225, 2.7711, 1.68893),
        (-90.324, 2.0186, None),  # 15
        (28.0506, 3.1787, 1.6935),
        (-2636.8632, 0.15, None),
        (39.1864, 1.1258, 1.80518),
        (19.3955, d19, None),
        (-12.9017, 1.1, 1.80518),  # 20
        (-80.1346, 3.2462, 1.618),
        (-16.4092, 0.15, None),
        (107.9466, 3.4803, 1.618),
        (-24.786, 0.15, None),
        (-1955.5129, 2.2026, 1.6935),  # 25
        (-56.6045, d26, None),
        (INF, 24.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.57, 1.54771),
        (INF, 1.0, None),  # 30
        (INF, 0.8, 1.523),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414799B1/example-5")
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
