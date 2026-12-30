"""Zoom lens, 9 elements, 28.84 to 78 mm, f/4.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12, d18
    1: (3.269, 0.341, 13.14, 4.20794),
    2: (2.397, 1.213, 6.88, 21.478999),
    3: (3.09, 0.52, 2.507, 51.046727),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.0209e-05, -5.9663e-09, -2.1208e-09),
}  # fmt: skip


def rows(d2, d8, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-29.935, 1.3, 1.65844),  # 1
        (276.982, d2, None),
        (29.323, 2.447, 1.60342),
        (-875.557, 1.912, None),
        (-17.829, 2.088, 1.834),  # 5
        (-61.216, 0.179, None),
        (125.064, 3.688, 1.51633),
        (-20.368, d8, None),
        (27.111, 5.774, 1.53996),
        (-10.124, 1.2, 1.8061),  # 10
        (-18.618, 0.8, None),
        (INF, d12, None),
        (-39.357, 3.517, 1.59551),
        (-14.726, 1.092, None),
        (-16.637, 1.193, 1.744),  # 15
        (-43.461, 4.546, None),
        (-12.395, 1.8, 1.6968),
        (-62.066, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5483380A/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
