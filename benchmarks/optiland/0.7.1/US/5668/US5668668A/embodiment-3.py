"""Zoom lens, 14 elements, 20.5 to 34 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d17, d26
    1: (18.54847, 3.49271, 1.3, 9.14416, 39.817864),
    2: (12.02987, 3.02353, 3.89859, 7.61705, 42.265381),
    3: (6.96334, 6.52852, 6.19148, 5.08422, 45.443719),
    4: (1.0, 11.0959, 7.83521, 2.0, 51.775622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.1617e-06, 7.6785e-09, -1.3588e-11, 2.2624e-14),
}  # fmt: skip


def rows(d8, d11, d13, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (42.2787, 2.5, 1.77279),  # 1
        (18.5956, 12.8205, None),
        (-83.4503, 2.0, 1.78797),
        (43.686, 3.3554, None),
        (-313.6719, 2.6689, 1.75692),  # 5
        (-98.062, 0.2, None),
        (37.0798, 3.6299, 1.75692),
        (78.4894, d8, None),
        (49.4652, 1.2, 1.71736),
        (24.3696, 9.9505, 1.5186),  # 10
        (-57.419, d11, None),
        (39.569, 2.8332, 1.713),
        (126.0564, d13, None),
        (INF, 2.0, None),
        (-39.3369, 1.2, 1.7481),  # 15
        (25.958, 3.2949, 1.80518),
        (115.5584, d17, None),
        (55.1843, 4.2195, 1.65844),
        (-54.8544, 1.5, None),
        (48.388, 2.0, 1.7847),  # 20
        (27.2065, 2.0504, None),
        (157.1203, 2.7578, 1.79668),
        (-119.4629, 0.2, None),
        (319.2649, 6.1314, 1.6228),
        (-19.7617, 1.7, 1.86074),  # 25
        (-51.3296, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
