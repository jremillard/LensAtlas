"""Zoom lens, 7 elements, 21.85 to 55.91 mm, f/5.1 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.35, 3.87783),
    2: (5.35, 14.259144),
    3: (2.4, 33.816888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (9.7759, -0.00029015, -3.0505e-06, 4.9592e-08, -3.3698e-09, 0.0),
    4: (-44.61, 0.00030442, 4.0461e-06, 4.1349e-08, 1.9857e-09, 0.0),
    10: (145.79, 7.5964e-05, 8.4054e-06, -3.9384e-07, 1.0418e-08, -9.1007e-11),
    11: (-51.166, 9.9228e-06, 6.2748e-06, -2.075e-07, 3.5904e-09, -3.0505e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.8, 1.84666),  # 1
        (58.277, 0.5, None),
        (35.0, 1.2, 1.583),
        (34.558, 2.57, None),
        (-24.873, 0.6, 1.7859),  # 5
        (14.45, 2.15, 1.54072),
        (-14.474, 0.2, None),
        (30.39, 2.48, 1.48749),
        (-8.906, d9, None),
        (85.0, 1.7, 1.583),  # 10
        (84.25, 5.7, None),
        (-7.789, 0.8, 1.7725),
        (-25.813, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185050B1/example-6")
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
out["bf_3"] = focus(lens)
print(json.dumps(out))
