"""Zoom lens, 17 elements, 29 to 77.6 mm, f/2.86 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d20, d32
    1: (INF, 0.93938, 21.31286, 12.73417, 37.63201),
    2: (INF, 24.79977, 7.73498, 3.99403, 61.79593),
    3: (INF, 48.17001, 1.34092, 4.49317, 82.0066),
    4: (818.1055, 0.93938, 22.25178, 11.79525, 37.63201),
    5: (1412.0083, 24.79977, 8.37011, 3.3589, 61.79593),
    6: (2188.4106, 48.17001, 1.90731, 3.92678, 82.0066),
    7: (308.3856, 0.93938, 23.60618, 10.44085, 37.63201),
    8: (282.6795, 24.79977, 10.31641, 1.4126, 61.79593),
    9: (244.9934, 48.17001, 4.76931, 1.06478, 82.0066),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (9.2317, 2.1321e-06, -4.9393e-09, 8.0114e-13, -4.5786e-15),
    11: (-1.8597, -3.4743e-06, 1.1086e-08, -7.0306e-14, 4.9612e-14),
}  # fmt: skip


def rows(d5, d12, d20, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (922.406, 2.0, 1.834),  # 1
        (173.2713, 8.0, 1.49782),
        (-208.3079, 0.1, None),
        (63.0348, 5.5, 1.49782),
        (107.1998, d5, None),  # 5
        (87.0165, 1.7, 1.840421),
        (19.3175, 11.2137, None),
        (65.5226, 9.0, 1.7552),
        (-22.1122, 1.7, 1.772789),
        (270.4192, 4.0, None),  # 10
        (-31.1321, 1.7, 1.79631),
        (-73.0999, d12, None),
        (INF, 3.0, None),
        (-104.647, 4.0, 1.5168),
        (-52.6211, 0.1, None),  # 15
        (-318.9001, 5.5, 1.5168),
        (-64.7452, 0.1, None),
        (60.2972, 12.0, 1.49782),
        (-39.9901, 2.0, 1.804581),
        (-102.3921, d20, None),  # 20
        (49.7528, 7.5, 1.61272),
        (-329.0999, 1.8, 1.713),
        (64.776, 7.0, None),
        (INF, 5.0267, None),
        (83.3893, 2.0, 1.796681),  # 25
        (50.4081, 3.0, None),
        (137.6281, 7.0, 1.61272),
        (-62.4447, 0.1, None),
        (90.1249, 10.0, 1.6968),
        (-85.5857, 1.9555, None),  # 30
        (-48.6436, 2.0, 1.79631),
        (552.4782, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5930051A/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_5"] = magnification(lens)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_6"] = magnification(lens)
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_7"] = magnification(lens)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_8"] = magnification(lens)
out["bf_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_9"] = magnification(lens)
out["bf_9"] = focus(lens)
print(json.dumps(out))
