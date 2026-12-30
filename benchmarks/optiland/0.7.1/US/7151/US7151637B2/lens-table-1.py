"""Zoom lens, 15 elements, 7.27 to 34.94 mm, f/2.44 to 3.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d21, d25, d29
    1: (0.5, 18.5, 1.39, 2.41, 4.81),
    2: (13.75, 7.14, 3.92, 3.95, 7.68),
    3: (25.02, 2.0, 7.46, 14.01, 5.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -7.8184e-05, -1.4968e-06, 1.6607e-08, -3.0609e-10),
    15: (0.0, -4.881e-06, -1.4792e-06, 3.2464e-08, -5.7274e-10),
    16: (0.0, 0.000111422, -1.38829e-06, 2.48696e-08, -4.72103e-10),
}  # fmt: skip


def rows(d5, d13, d21, d25, d29):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (92.984, 2.3, 1.84666),  # 1
        (53.176, 5.56, 1.48749),
        (633.665, 0.2, None),
        (36.654, 5.26, 1.72916),
        (119.187, d5, None),  # 5
        (49.09, 1.7, 1.7725),
        (10.001, 2.75, None),
        (16.722, 1.5, 1.58313),
        (8.732, 5.24, None),
        (-14.056, 1.0, 1.497),  # 10
        (50.111, 0.2, None),
        (27.235, 2.47, 1.84666),
        (-101.004, d13, None),
        (INF, 1.05, None),
        (16.683, 4.0, 1.6935),  # 15
        (124.749, 1.98, None),
        (-44.242, 2.06, 1.52249),
        (-16.226, 2.28, None),
        (-111.996, 1.0, 1.84666),
        (15.401, 4.45, 1.497),  # 20
        (-15.401, d21, None),
        (37.023, 2.44, 1.84666),
        (-37.023, 0.4, None),
        (-30.255, 1.2, 1.801),
        (30.255, d25, None),  # 25
        (17.52, 3.28, 1.497),
        (-101.995, 1.77, None),
        (-72.328, 1.21, 1.71736),
        (INF, d29, None),
        (INF, 0.8, 1.51633),  # 30
        (INF, 0.92, 1.54771),
        (INF, 0.8, None),
        (INF, 0.5, 1.51633),
        (INF, 0.99, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7151637B2/lens-table-1")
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
