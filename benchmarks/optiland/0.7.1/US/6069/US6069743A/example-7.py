"""Zoom lens, 9 elements, 5 to 50.04 mm, f/3.06 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d14, d16, d19, d23
    1: (1.0, 24.646, 1.6, 5.509, 4.319, 0.997434),
    2: (14.563, 11.083, 1.0, 3.974, 6.441, 0.992331),
    3: (24.646, 1.0, 3.177, 5.934, 2.318, 0.98574),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.62056e-10, 9.86207e-15, 9.87197e-17, 0.0),
    13: (0.0, -8.7683e-06, 1.6478e-06, -1.5548e-08, 0.0),
    15: (0.0, -0.00011721, 8.4083e-06, -7.7893e-07, 2.7731e-08),
    19: (0.0, 0.00041993, 5.0707e-06, -2.9778e-07, 6.336e-09),
}  # fmt: skip


def rows(d8, d13, d14, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 1.0, 1.51633),  # 1
        (INF, 1.0, None),
        (106.25102, 0.0, 1001.0),
        (106.25555, 1.4, 1.84666),
        (34.45, 5.7, 1.72),  # 5
        (-194.976, 0.15, None),
        (27.039, 3.6, 1.72916),
        (68.646, d8, None),
        (57.821, 0.9, 1.83481),
        (8.6, 4.0, None),  # 10
        (-14.749, 0.9, 1.62041),
        (11.056, 2.5, 1.84666),
        (161.494, d13, None),
        (INF, d14, None),
        (10.593, 2.5, 1.48749),  # 15
        (40.143, d16, None),
        (10.2, 0.9, 1.84666),
        (5.734, 8.4, 1.72916),
        (100.987, d19, None),
        (INF, 2.0, 1.54771),  # 20
        (INF, 1.0, None),
        (INF, 1.0, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069743A/example-7")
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
