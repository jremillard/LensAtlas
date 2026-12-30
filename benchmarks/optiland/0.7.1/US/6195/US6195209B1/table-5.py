"""Projection lens with small lateral color for a small panel, 51.4-73.9 mm, F/2.81, table 5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d7, d20, d24
    1: (2265.8, 78.612, 26.342, 19.043, 0.453),
    2: (2722.6, 40.873, 26.342, 30.135, 0.432),
    3: (3311.0, 7.086, 26.342, 44.452, 0.409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.781e-08, 3.8833e-11, 4.3571e-15, -1.0785e-18, -3.9211e-22, 6.9576e-26),
    2: (-1.2, 4.3607e-07, 1.0988e-10, -3.6564e-14, 2.5559e-17, 1.2829e-20, -7.5081e-24),
    19: (0.0, -7.7096e-07, -5.1172e-11, -2.0446e-14, 1.5579e-17, -2.9214e-21, -7.1999e-25),
}  # fmt: skip


def rows(d5, d7, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (316.4987, 9.0, 1.49),  # 1
        (48.5107, 79.22, None),
        (-68.2336, 4.1, 1.497),
        (290.7899, 7.0, 1.8042),
        (-157.0756, d5, None),  # 5
        (154.9494, 8.14, 1.80518),
        (758.2655, d7, None),
        (-1067.2049, 8.92, 1.497),
        (-119.5453, 13.48, None),
        (-78.2658, 6.0, 1.67268),  # 10
        (158.5274, 13.5, 1.497),
        (-158.5274, 0.1, None),
        (139.1541, 16.7, 1.497),
        (-176.7399, 35.55, None),
        (112.215, 19.3, 1.497),  # 15
        (-157.8763, 0.9, None),
        (-217.6579, 8.0, 1.53172),
        (217.6579, 8.72, None),
        (-1204.793, 9.0, 1.49),
        (-266.7334, d20, None),  # 20
        (INF, 17.0, None),
        (INF, 55.0, 1.5168),
        (INF, 2.5, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-5")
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
