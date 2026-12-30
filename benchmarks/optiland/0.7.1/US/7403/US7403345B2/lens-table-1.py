"""Zoom lens, 7 elements, 6.42001 to 18.4896 mm, f/1.8604 to 3.404. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13, d17
    1: (14.77955, 2.2, 2.38783, 3.16783, 0.50014),
    2: (7.26463, 6.46215, 2.2723, 2.3023, 0.50001),
    3: (2.92947, 10.5446, 3.76136, 1.6, 0.49987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.8817, 0.0, 3.6881e-06, -5.5124e-08, 0.0),
    3: (-2.9323, 3.6856e-05, 5.0066e-06, -5.9251e-08, 0.0),
    5: (-1.827, -0.00034535, -2.1823e-05, -7.8527e-08, 0.0),
    6: (-5.3587, -0.000376, -4.8554e-06, -2.1415e-07, 0.0),
    7: (0.1274, 8.304e-05, 1.9928e-05, 5.0707e-07, 8.1677e-09),
    10: (57.7596, -0.00017412, -4.6146e-06, 1.1872e-06, 0.0),
    12: (0.0, -0.00041049, 3.1634e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-13.2566, 0.8, 1.497),  # 1
        (13.1877, 0.4237, 1.63494),
        (20.8972, d3, None),
        (INF, 0.3, None),
        (8.6234, 1.8201, 1.83481),  # 5
        (-28.1231, 0.0791, None),
        (7.0624, 1.7619, 1.83481),
        (-462.1726, 0.4, 1.8081),
        (3.9333, d9, None),
        (-34.2928, 0.5, 1.52542),  # 10
        (22.6658, d11, None),
        (63.7715, 1.38, 1.83481),
        (-9.6, d13, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7403345B2/lens-table-1")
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
print(json.dumps(out))
