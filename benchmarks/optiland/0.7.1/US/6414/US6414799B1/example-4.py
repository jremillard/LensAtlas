"""Zoom lens, 17 elements, 9.1 to 35.999 mm, f/2.04 to 2.567. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.0, 28.955, 12.997, 5.987, 1.5, 1.29),
    2: (17.41, 12.545, 9.06, 7.331, 4.093, 1.29),
    3: (28.125, 1.83, 1.5, 11.164, 7.821, 1.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.3206e-05, -3.4393e-08, -8.8948e-11, -1.139e-12),
    26: (0.0, 5.9803e-06, -1.6502e-08, 1.1359e-10, -8.3588e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (74.8822, 2.5, 1.84666),  # 1
        (43.0184, 7.7167, 1.618),
        (215.4918, 0.15, None),
        (56.6744, 5.2608, 1.788),
        (210.6354, d5, None),  # 5
        (115.8384, 1.9, 1.7725),
        (13.4369, 6.6384, None),
        (-184.0079, 1.4, 1.84666),
        (51.9993, 3.0871, None),
        (-70.1095, 1.3, 1.48749),  # 10
        (20.8898, 4.1, 1.80518),
        (-225.1451, d12, None),
        (INF, d13, None),
        (282.5453, 3.7429, 1.84666),
        (-130.6731, 3.2521, None),  # 15
        (14.8931, 3.4036, 1.6935),
        (55.3558, 0.15, None),
        (31.8221, 0.9821, 1.53172),
        (12.5428, d19, None),
        (-37.2538, 1.1, 1.80518),  # 20
        (22.6199, 3.6567, 1.618),
        (-51.918, 0.15, None),
        (58.125, 3.1659, 1.618),
        (-47.9539, 0.15, None),
        (49.816, 3.085, 1.6935),  # 25
        (-68.4373, d26, None),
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
    lens = Optic("US6414799B1/example-4")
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
