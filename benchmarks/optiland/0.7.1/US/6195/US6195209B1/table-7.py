"""Projection lens with small lateral color for a small panel, 33.5-61.6 mm, F/3, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d20, d26
    1: (4111.0, 67.439, 24.78, 0.542),
    2: (5555.0, 33.926, 44.123, 0.524),
    3: (7635.4, 7.647, 72.1, 0.497),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.5693e-07, 1.6484e-10, -5.1517e-14, 1.8104e-18, 2.723e-21, -4.1156e-25),
    2: (-0.74, -2.1755e-07, -1.4824e-10, 4.9982e-13, -4.8115e-16, 1.9448e-19, -2.8216e-23),
    19: (30.0, -3.9107e-07, 3.4985e-11, -1.1275e-13, 1.8514e-16, -1.1746e-19, 1.726e-23),
    20: (0.0, -7.8363e-09, -5.8343e-11, 2.1161e-13, -2.1799e-16, 1.2824e-19, -4.2405e-23),
}  # fmt: skip


def rows(d5, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (175.6293, 8.0, 1.49),  # 1
        (49.667, 109.5036, None),
        (-52.236, 3.4, 1.497),
        (140.9472, 6.0, 1.84666),
        (3357.669, d5, None),  # 5
        (183.0864, 4.0, 1.691),
        (44.5967, 13.0, 1.72825),
        (-92.8846, 0.1, None),
        (140.565, 10.0, 1.497),
        (-62.0392, 4.2, 1.7552),  # 10
        (827.4523, 5.99376, None),
        (-59.2354, 4.1, 1.7552),
        (134.9261, 11.2, 1.456),
        (-74.3776, 14.32146, None),
        (292.223, 13.0, 1.456),  # 15
        (-85.7082, 0.23, None),
        (INF, 10.7, 1.456),
        (-91.5651, 0.5, None),
        (-372.4648, 8.0, 1.49),
        (-433.2704, d20, None),  # 20
        (INF, 35.0, 1.5168),
        (INF, 1.0, None),
        (INF, 67.5, 1.5168),
        (INF, 4.0, None),
        (INF, 3.0, 1.50847),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-7")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
