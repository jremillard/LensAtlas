"""Zoom lens, 17 elements, 19.055 to 269.11 mm, f/3.59 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d27, d30
    1: (2.285, 32.332, 1.576, 5.91, 3.076, 26.752524),
    2: (33.601, 9.971, 4.737, 2.749, 6.815, 52.969719),
    3: (67.323, 1.313, 4.968, 2.517, 1.973, 89.582485),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -8.7198e-06, 9.409e-08, -1.3584e-09, 1.4916e-11, -2.8479e-14),
    15: (0.0, 1.2313e-05, 6.2655e-08, -5.7934e-10, 7.7155e-12, 0.0),
    22: (0.0, -9.8578e-06, 1.2231e-08, -8.13e-10, 4.814e-12, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (123.707, 1.576, 1.84666),  # 1
        (81.661, 9.873, 1.48749),
        (-423.32, 0.131, None),
        (67.807, 6.626, 1.497),
        (212.196, d5, None),  # 5
        (80.374, 1.182, 1.8042),
        (16.407, 8.163, None),
        (-34.026, 1.182, 1.8042),
        (80.604, 0.131, None),
        (35.713, 5.334, 1.84666),  # 10
        (-40.356, 1.939, None),
        (-24.568, 1.182, 1.7725),
        (-297.425, d13, None),
        (23.382, 3.95, 1.58313),
        (-155.086, 1.829, None),  # 15
        (INF, 4.277, None),
        (61.676, 1.182, 1.84666),
        (18.826, 5.609, 1.497),
        (-37.572, d19, None),
        (-124.038, 1.182, 1.7725),  # 20
        (13.52, 3.791, 1.68893),
        (51.183, d22, None),
        (545.445, 2.688, 1.8061),
        (-40.132, 3.034, None),
        (22.964, 5.13, 1.48749),  # 25
        (-32.001, 1.313, 1.84666),
        (-173.271, d27, None),
        (188.055, 2.083, 1.76182),
        (-56.446, 1.182, 1.7725),
        (33.481, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150450B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
