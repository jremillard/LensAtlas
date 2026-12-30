"""Zoom lens, 13 elements, 4.73 to 115.89 mm, f/1.65 to 3.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.9, 27.19, 5.93, 9.79),
    2: (26.58, 1.5, 13.78, 1.94),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.0221322, -0.0019235797, 0.00013027966, 1.736652e-05, 1.5046889e-06, -3.3345113e-07, -1.6110754e-07, -1.3984814e-08, 6.3300277e-09),
    14: (0.0918486, -0.002348276, 0.00011799512, 7.7277771e-06, -1.9295649e-06, -4.4497886e-07, -8.2921405e-08, -1.8117618e-08, 6.2396871e-09),
    16: (0.11414, -0.00020387453, 2.9989879e-05, 3.0568721e-06, 8.3758704e-07, -8.816837e-08, -4.1671084e-08, 2.5841847e-09, 1.9748703e-09),
    17: (0.0198806, 0.00012250179, -1.9184111e-05, 1.2085674e-05, 2.2162502e-06, 9.4573739e-08, -7.0105553e-08, -1.5557198e-08, 5.159748e-09),
    24: (3.5688868, 0.00028657767, -0.00017134058, 1.6753686e-06, -4.3416944e-07, 4.6375967e-07, -1.7513336e-10, -1.3944979e-08, 1.2200677e-09),
    25: (0.720581, -0.00012964779, 0.00021434286, -4.1522668e-05, 2.3115174e-06, 6.2401239e-07, -3.2871543e-09, -1.754256e-08, 1.4799733e-09),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (50.2815, 1.55, 1.92286),  # 1
        (34.1434, 6.31, 1.497),
        (143.5371, 0.1, None),
        (41.3017, 4.5, 1.618),
        (157.2619, 0.1, None),  # 5
        (32.479, 3.0, 1.72916),
        (66.0618, d7, None),
        (76.5809, 0.72, 2.00069),
        (7.0661, 3.8, None),
        (-31.0614, 0.71, 1.883),  # 10
        (10.0, 4.1, 1.92286),
        (-27.605, 0.1, None),
        (34.6344, 1.0, 1.50957),
        (18.105, d14, None),
        (INF, 2.09, None),  # 15
        (12.8011, 2.8, 1.80348),
        (-477.5097, 2.9, None),
        (800.0, 0.66, 1.80518),
        (12.2673, d19, None),
        (18.544, 3.8, 1.497),  # 20
        (-24.8153, 1.0, None),
        (-12.5, 0.75, 1.92286),
        (-39.7795, 0.1, None),
        (26.5943, 3.8, 1.80348),
        (-14.9415, d25, None),  # 25
        (INF, 1.65, 1.5168),
        (INF, 1.4, None),
        (INF, 0.33, 1.5168),
        (INF, 1.03, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8670186B2/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
