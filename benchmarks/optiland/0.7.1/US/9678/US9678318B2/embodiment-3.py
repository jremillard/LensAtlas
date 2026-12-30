"""Zoom lens, 29 elements, 20 to 160 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 31
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d27, d30
    1: (0.69, 41.68, 9.4),
    2: (30.37, 8.49, 12.91),
    3: (44.35, 6.5, 0.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.764826, 2.02728e-07, 5.93168e-11, -1.7616e-13, 2.73743e-16, -2.2696e-19, 9.46924e-23, -1.56898e-26),
    19: (1.02944, 4.84636e-06, -9.64701e-09, 5.80327e-11, -3.77375e-13, 1.18904e-15, -9.44522e-19, -1.67064e-21),
}  # fmt: skip


def rows(d18, d27, d30):
    """Surfaces 1 to 51: radius, thickness, index."""
    return [
        (1464.3778, 3.2, 1.772499),  # 1
        (64.03231, 23.73215, None),
        (-120.19877, 2.7, 1.772499),
        (-7122.29818, 0.19535, None),
        (135.38385, 5.79104, 1.92286),  # 5
        (290.21299, 1.99903, None),
        (251.24989, 14.7669, 1.620411),
        (-111.29663, 0.19558, None),
        (15648.7498, 11.6337, 1.496999),
        (-85.55687, 2.5, 1.8),  # 10
        (-263.13162, 7.30434, None),
        (122.72575, 2.5, 1.737999),
        (58.33771, 17.98321, 1.496999),
        (-306.67066, 0.2, None),
        (103.17491, 9.28268, 1.53715),  # 15
        (-760.39964, 0.2, None),
        (86.72637, 6.50027, 1.79),
        (224.07742, d18, None),
        (74.69742, 1.2, 1.882997),
        (18.69569, 4.61081, None),  # 20
        (111.1942, 6.40794, 1.84666),
        (-21.51662, 0.7, 1.882997),
        (195.15304, 3.40085, None),
        (-23.6129, 0.7, 1.531717),
        (102.69381, 0.16, None),  # 25
        (51.03251, 3.67799, 1.613397),
        (-108.33345, d27, None),
        (-33.59267, 0.9, 1.651597),
        (135.24634, 2.33683, 1.808095),
        (-395.42324, d30, None),  # 30
        (INF, 1.29353, None),
        (1023.63042, 4.51438, 1.754998),
        (-58.25333, 0.2, None),
        (68.9886, 5.01187, 1.618),
        (-201.2472, 0.2, None),  # 35
        (57.87442, 5.13367, 1.496999),
        (-253.95832, 1.2, 2.001),
        (155.76709, 0.19935, None),
        (43.83937, 10.52855, 1.51633),
        (-50.95133, 1.1, 1.772499),  # 40
        (89.6733, 22.97015, None),
        (50.15394, 4.85521, 1.48749),
        (-44.57995, 0.24116, None),
        (28.14197, 5.77865, 1.48749),
        (-36.79546, 1.0, 2.00069),  # 45
        (26.56639, 2.41025, None),
        (180.15182, 7.09223, 1.808095),
        (-16.09271, 1.0, 1.882997),
        (204.71944, 6.09212, None),
        (34.10624, 4.80075, 1.48749),  # 50
        (-632.14267, 37.88, None),  # 51
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9678318B2/embodiment-3")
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
