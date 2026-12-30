"""Zoom lens, 22 elements, 28.8613 to 242.4803 mm, f/3.6947 to 6.5024. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27, d30, d35, d37
    1: (0.5, 22.3479, 3.7761, 10.6946, 2.9882, 14.4999, 1.18),
    2: (17.1786, 9.9935, 1.4885, 12.8175, 9.7468, 21.7607, 1.3),
    3: (60.3968, 0.5, 0.5, 2.3874, 26.5139, 36.2096, 1.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.328e-06, -1.98034e-10, 5.12477e-11, -2.68318e-13, 6.60253e-16),
    14: (0.0, -8.1019e-06, -3.29038e-09, 5.37369e-11, -1.91966e-13, 0.0),
    28: (0.0, 3.04575e-06, -6.2154e-09, 2.01877e-10, 9.38087e-13, 0.0),
    33: (0.0, 3.07981e-05, 3.50357e-08, 1.94261e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d27, d30, d35, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (100.1564, 0.8, 1.95375),  # 1
        (66.6606, 7.4198, 1.497),
        (-1544.503, 0.2, None),
        (64.8149, 5.9889, 1.497),
        (376.7122, d5, None),  # 5
        (86.8479, 0.3, 1.5146),
        (86.3426, 1.0, 1.7725),
        (16.8673, 5.4906, None),
        (-85.0169, 0.8, 1.72916),
        (16.2048, 5.8111, 1.85026),  # 10
        (-101.909, 3.1402, None),
        (-20.6936, 0.8, 1.72916),
        (-41.1473, 0.2, 1.5146),
        (-41.1473, d14, None),
        (INF, 1.0, None),  # 15
        (29.2268, 0.8138, 1.95375),
        (16.1615, 6.1792, 1.497),
        (-15.449, 0.8, 1.72916),
        (-44.6112, 0.2, None),
        (24.3718, 3.8548, 1.80809),  # 20
        (46.2223, d21, None),
        (107.6388, 4.7503, 1.5168),
        (-19.0311, 0.8, 1.90366),
        (-26.3749, 0.2, None),
        (39.2976, 0.8, 2.001),  # 25
        (12.9805, 6.1326, 1.62004),
        (-102.7038, d27, None),
        (177.1019, 0.2, 1.5146),
        (182.8385, 0.8, 1.497),
        (22.9019, d30, None),  # 30
        (100.6066, 4.3907, 1.59551),
        (-38.0008, 5.9208, None),
        (-17.5398, 0.2, 1.5146),
        (-19.9917, 1.0, 1.72916),
        (-88.4082, d35, None),  # 35
        (INF, 2.5, 1.5168),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10627609B2/table-25")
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
