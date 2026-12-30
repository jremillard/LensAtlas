"""Zoom lens, 9 elements, 34.994 to 79.92 mm, f/3.6 to 8.22. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (11.886, 6.07785),
    2: (5.946, 24.652841),
    3: (2.697, 47.855851),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.8719e-05, 1.4994e-07, -6.9203e-09),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-26.612, 1.3, 1.6583),  # 1
        (-84.007, 1.8, None),
        (17.236, 2.34, 1.66892),
        (47.927, 1.2, None),
        (-43.062, 1.2, 1.801),  # 5
        (38.181, 0.7, None),
        (51.336, 2.16, 1.5725),
        (-39.936, 2.4, None),
        (31.441, 4.38, 1.61765),
        (-8.94, 1.2, 1.79952),  # 10
        (-18.73, 0.8, None),
        (INF, d12, None),
        (-20.146, 2.04, 1.66998),
        (-13.667, 2.82, None),
        (-13.74, 1.2, 1.63854),  # 15
        (-52.693, 3.61, None),
        (-12.882, 1.8, 1.6968),
        (-26.219, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5483380A/example-4")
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
