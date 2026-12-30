"""Zoom lens, 14 elements, 11.261 to 31.782 mm, f/1.751 to 2.806. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.56  # no value depends on it

POSITIONS = {  # object distance, d2, d7, d12, d17
    1: (INF, 1.494, 16.132, 13.682, 0.95),
    2: (INF, 11.435, 6.191, 8.759, 5.873),
    3: (INF, 15.728, 1.898, 0.9, 13.732),
    4: (800.0, 1.231, 16.395, 13.682, 0.95),
    5: (1000.0, 11.192, 6.434, 8.759, 5.873),
    6: (1500.0, 15.565, 2.061, 0.9, 13.732),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.8763e-05, -3.4122e-08, 1.5077e-09, -1.3021e-11),
    14: (0.0, 4.4057e-05, -4.3664e-08, 1.4976e-09, -1.37e-11),
}  # fmt: skip


def rows(d2, d7, d12, d17):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (86.675, 3.434, 1.7725),  # 1
        (309.707, d2, None),
        (100.999, 0.8, 1.8707),
        (18.364, 7.328, None),
        (-28.194, 0.8, 1.64),  # 5
        (31.328, 1.997, 1.9861),
        (57.231, d7, None),
        (47.655, 2.237, 2.001),
        (-54.877, 0.6, 1.9037),
        (232.96, 1.331, None),  # 10
        (INF, 0.0, None),
        (INF, d12, None),
        (16.5, 4.958, 1.535),
        (-74.761, 2.924, None),
        (27.34, 0.8, 2.0509),  # 15
        (12.5, 6.208, 1.5503),
        (-26.321, d17, None),
        (-75.493, 0.8, 1.8467),
        (20.395, 5.48, None),
        (87.677, 3.326, 1.5503),  # 20
        (-38.575, 0.133, None),
        (40.026, 7.383, 1.8081),
        (-18.925, 0.8, 1.4875),
        (951.095, 3.463, None),
        (-23.232, 0.8, 1.8467),  # 25
        (-110.581, 5.3, None),
        (INF, 1.2, 1.5163),
        (INF, 0.6, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11487092B2/table-6")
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
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
