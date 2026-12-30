"""Zoom lens, 13 elements, 17 to 55 mm, f/3.44 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.85  # no value depends on it

POSITIONS = {  # d2, d6, d11, d17, d19, d24
    1: (29.28, 36.41, 1.98, 5.15, 1.0, 45.951133),
    2: (36.15, 7.33, 24.19, 2.65, 3.5, 45.948776),
    3: (26.78, 1.7, 39.18, 0.57, 5.58, 45.942368),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.99107, 4.02739e-06, -8.89153e-10, 1.66414e-12, -1.31092e-15, 8.65049e-19),
    10: (0.0, -3.86204e-06, 2.47475e-09, -2.42565e-11, 9.35867e-14, -1.366e-16),
    18: (0.0, 6.13749e-06, 2.62274e-08, 8.14687e-10, -1.197e-11, 5.17898e-14),
}  # fmt: skip


def rows(d2, d6, d11, d17, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (105.156, 2.7, 1.496999),  # 1
        (24.557, d2, None),
        (-79.541, 1.5, 1.740999),
        (100.713, 3.59, None),
        (100.339, 3.68, 1.698947),  # 5
        (-1203.013, d6, None),
        (62.92, 7.59, 1.618),
        (-42.666, 1.35, 1.85478),
        (-108.523, 0.2, None),
        (73.558, 7.56, 1.496999),  # 10
        (-56.908, d11, None),
        (INF, 2.9, None),
        (-55.809, 0.8, 1.658441),
        (15.148, 2.12, 1.92286),
        (41.652, 3.18, None),  # 15
        (-19.79, 1.5, 1.8),
        (-261.806, d17, None),
        (192.872, 3.54, 1.496999),
        (-18.94, d19, None),
        (160.222, 6.54, 1.59522),  # 20
        (-13.803, 0.9, 1.91082),
        (-37.294, 0.2, None),
        (146.359, 4.47, 1.59522),
        (-64.006, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9904044B2/embodiment-6")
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
