"""Zoom lens, 8 elements, 4.44 to 13.25 mm, f/2.8 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d17
    1: (INF, 14.48223, 1.09133, 1.22483),
    2: (INF, 5.03859, 3.60873, 5.77625),
    3: (INF, 1.25406, 2.32572, 11.33401),
    4: (100.0, 14.48223, 0.87438, 1.44178),
    5: (100.0, 5.03859, 2.93141, 6.45358),
    6: (100.0, 1.25406, 0.10262, 13.55711),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00012716, 3.2199e-07, 6.6503e-09),
    9: (0.0, 0.00035003, 4.0513e-05, 1.6543e-07),
    15: (0.0, 0.0021346, -1.3057e-05, 2.1992e-05),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.7756, 1.5879, 1.7725),  # 1
        (5.6681, 2.5513, None),
        (20.7456, 1.2445, 1.58313),
        (7.5238, 1.1886, None),
        (7.7066, 2.023, 1.84666),  # 5
        (11.6504, d6, None),
        (INF, 0.0, None),
        (16.0681, 1.0, 1.6935),
        (47.9698, 0.2157, None),
        (5.6486, 1.8679, 1.741),  # 10
        (-13.4522, 0.8327, None),
        (-12.9172, 1.6811, 1.80518),
        (6.8167, 1.3684, None),
        (-41.9906, 1.5946, 1.6935),
        (31.237, d15, None),  # 15
        (8.0174, 1.8839, 1.51633),
        (-23.5469, d17, None),
        (INF, 0.8, 1.51633),
        (INF, 1.36, 1.54771),
        (INF, 0.8, None),  # 20
        (INF, 0.75, 1.51633),
        (INF, 1.2, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-7")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
