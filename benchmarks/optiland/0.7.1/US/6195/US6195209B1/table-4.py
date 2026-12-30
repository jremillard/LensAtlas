"""Projection lens with small lateral color for a small panel, 31.4-59.2 mm, F/3, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d19, d25
    1: (4421.6, 70.803, 11.8, 0.18),
    2: (6083.2, 32.487, 29.862, 0.385),
    3: (8407.4, 4.037, 55.522, 0.366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.846e-07, -1.2374e-10, 3.6056e-15, 4.1919e-18, 1.7563e-21, -4.8084e-25),
    2: (-0.6, 4.6739e-07, 7.7888e-11, -1.0406e-13, -7.5454e-17, 6.6142e-20, -9.7771e-26),
    18: (0.0, -5.0533e-07, 1.8921e-11, -5.8477e-14, -1.3273e-17, 5.2172e-20, -2.4737e-23),
}  # fmt: skip


def rows(d6, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (152.1157, 8.0, 1.49),  # 1
        (40.306, 86.02596, None),
        (INF, 11.0, None),
        (-64.0652, 3.3, 1.497),
        (120.4233, 5.5, 1.76182),  # 5
        (INF, d6, None),
        (203.6135, 3.4, 1.8042),
        (33.1426, 14.0, 1.76182),
        (-106.0435, 4.53801, None),
        (278.2267, 10.1, 1.497),  # 10
        (-42.011, 3.9, 1.7552),
        (-613.6439, 6.70793, None),
        (-86.0046, 4.3, 1.7552),
        (103.4014, 10.8, 1.497),
        (-103.4014, 5.06806, None),  # 15
        (352.9613, 14.7, 1.497),
        (-54.336, 1.15342, None),
        (-503.5699, 7.0, 1.49),
        (-138.3938, d19, None),
        (INF, 92.0, 1.72825),  # 20
        (INF, 1.0, None),
        (INF, 59.0, 1.5168),
        (INF, 3.0, None),
        (INF, 1.5, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-4")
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
