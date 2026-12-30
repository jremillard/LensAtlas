"""Zoom lens, 8 elements, 25.501 to 99.75 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d15, d16
    1: (INF, 56.03614, 0.0, 49.60803),
    2: (INF, 23.44993, 7.56, 60.94803),
    3: (INF, 1.00632, 25.47, 87.81303),
    4: (823.8676, 58.90967, 0.0, 49.60803),
    5: (1453.8739, 25.11658, 7.56, 60.94803),
    6: (2946.3889, 1.84173, 25.47, 87.81305),
    7: (188.7318, 66.6802, 0.0, 49.60803),
    8: (203.0289, 33.48324, 7.56, 60.94803),
    9: (179.6589, 12.07807, 25.47, 87.81302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.4265, -8.7792e-06, -1.1664e-08, -5.2142e-12, -9.6219e-13, 2.3945e-16, -3.4981e-19),
}  # fmt: skip


def rows(d5, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (352.5641, 2.0, 1.796681),  # 1
        (24.0, 0.2, 1.55307),
        (18.1938, 9.05, None),
        (37.4301, 6.0, 1.805182),
        (103.4786, d5, None),  # 5
        (53.1509, 3.6, 1.5168),
        (-158.8191, 0.1, None),
        (23.5932, 6.7, 1.620409),
        (-62.4319, 1.3, 1.834),
        (83.8897, 2.3, None),  # 10
        (INF, 1.7, None),
        (192.7449, 5.83, 1.834),
        (20.1399, 1.2, None),
        (34.4818, 5.0, 1.51823),
        (-39.6056, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6487024B2/example-2")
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
out["bf_4"] = focus(lens)
out["m_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
out["m_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
out["m_6"] = magnification(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
out["m_7"] = magnification(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
out["m_8"] = magnification(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_9"] = focus(lens)
out["m_9"] = magnification(lens)
print(json.dumps(out))
