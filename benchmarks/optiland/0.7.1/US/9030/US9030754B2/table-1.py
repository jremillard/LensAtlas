"""Zoom lens, 17 elements, 18.5367 to 194.9328 mm, f/3.6102 to 6.3504. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d24, d32
    1: (1.5834, 27.0352, 8.0484, 43.6191),
    2: (26.0201, 11.2267, 3.4417, 75.7442),
    3: (47.9967, 1.8173, 1.7318, 97.0219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.65721e-05, 2.62792e-07, -4.94483e-09, 1.96956e-11),
    9: (0.0, -5.19679e-05, 1.86714e-07, -4.16967e-09, 1.29125e-11),
    21: (0.0, 1.25827e-05, -5.42177e-08, 1.41785e-09, -9.76635e-12),
    25: (0.0, 7.34439e-06, -5.33421e-07, -4.03799e-09, 2.33281e-11),
    26: (0.0, 4.99364e-05, -5.43708e-07, -3.84796e-09, 2.68169e-11),
}  # fmt: skip


def rows(d5, d13, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (79.2809, 1.2, 1.84666),  # 1
        (52.5933, 6.6, 1.497),
        (-614.1709, 0.2, None),
        (51.3606, 4.4, 1.51742),
        (174.6119, d5, None),  # 5
        (170.75, 1.1, 1.83481),
        (12.7102, 6.45, None),
        (-29.796, 1.0, 1.53103),
        (69.1204, 0.2, None),
        (50.9813, 4.2, 1.80518),  # 10
        (-23.0148, 0.45, None),
        (-19.4291, 0.7, 1.7725),
        (-433.4039, d13, None),
        (INF, 0.9, None),
        (30.2112, 3.5, 1.48749),  # 15
        (-37.6753, 2.5202, None),
        (22.4251, 3.2, 1.48749),
        (-111.3518, 0.47, None),
        (-46.0666, 0.8, 1.84666),
        (-1662.1485, 1.5101, None),  # 20
        (-45.6126, 0.2, 1.5146),
        (-45.1441, 0.7, 1.834),
        (17.4864, 3.0, 1.80518),
        (238.2673, d24, None),
        (38.3664, 1.2, 1.53103),  # 25
        (43.8962, 0.2088, None),
        (35.4894, 5.4, 1.5168),
        (-21.7154, 0.2, None),
        (-45.1186, 0.8, 1.90366),
        (27.7122, 0.33, None),  # 30
        (32.9835, 4.5, 1.61293),
        (-37.735, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9030754B2/table-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
