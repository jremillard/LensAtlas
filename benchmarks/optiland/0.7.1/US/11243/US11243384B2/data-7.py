"""Zoom lens, 16 elements, 17.5 to 33.95 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.87  # no value depends on it

POSITIONS = {  # d8, d10, d13, d14, d17, d21, d30
    1: (23.15, 8.29, 3.01, 14.08, 1.6, 7.15, 13.006634),
    2: (9.97, 6.97, 10.37, 1.49, 6.83, 4.1, 18.93064),
    3: (1.5, 5.2, 6.94, 0.7, 11.83, 0.24, 28.451603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 7.61718e-06, -8.84394e-09, 2.88322e-11, -8.32552e-14, 1.42883e-16, -1.27136e-19, 4.88007e-23),
    2: (-0.855776, -1.88772e-06, -1.88484e-08, -5.47491e-11, 5.77353e-13, -3.51848e-15, 5.67714e-18, 0.0),
    3: (0.0, -8.79443e-06, -1.25224e-07, 1.1878e-09, -4.0163e-12, 6.66396e-15, -5.30699e-18, 1.49876e-21),
    4: (0.0, 4.4059e-06, -1.05557e-07, 1.45397e-09, -5.90232e-12, 1.48245e-14, -1.7569e-17, 0.0),
    27: (0.0, -7.88452e-05, 3.78977e-07, -1.39402e-09, 4.18891e-12, -8.96741e-15, 1.70441e-17, -4.71517e-20),
    28: (0.0, -5.85438e-05, 3.70343e-07, -1.24198e-09, 2.92019e-12, -3.79238e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d10, d13, d14, d17, d21, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (3000.0, 2.5, 1.58313),  # 1
        (17.002, 10.55, None),
        (-3000.0, 2.0, 1.854),
        (103.357, 5.92, None),
        (-53.771, 1.2, 1.59522),  # 5
        (71.813, 0.15, None),
        (44.932, 5.27, 1.84666),
        (-800.0, d8, None),
        (79.977, 2.58, 1.883),
        (-272.703, d10, None),  # 10
        (52.267, 1.0, 1.85896),
        (21.846, 5.57, 1.53172),
        (469.847, d13, None),
        (INF, d14, None),
        (27.673, 1.25, 2.00069),  # 15
        (20.61, 8.99, 1.51728),
        (-69.015, d17, None),
        (-85.413, 3.95, 1.92286),
        (-23.17, 0.97, 1.8515),
        (102.176, 6.09, None),  # 20
        (INF, d21, None),
        (30.453, 10.01, 1.497),
        (-53.15, 0.15, None),
        (43.938, 10.52, 1.497),
        (-26.899, 1.2, 2.0509),  # 25
        (253.382, 4.87, None),
        (-60.453, 1.9, 1.854),
        (422.431, 0.15, None),
        (173.827, 3.57, 1.92286),
        (-128.113, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11243384B2/data-7")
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
