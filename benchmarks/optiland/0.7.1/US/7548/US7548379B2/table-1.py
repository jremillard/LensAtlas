"""Zoom projection lens, 12 elements, 15.88 to 30.6 mm, f/2.29 to 3.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d9, d13, d22, d24
    1: (4.26, 25.64, 34.03, 0.4930343),
    2: (3.89, 11.05, 43.48, 0.4834494),
    3: (3.45, 0.79, 56.49, 0.4569393),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.157, 3.9418e-05, -8.5025e-08, 1.0953e-09, -6.49e-12, 2.2059e-14),
    17: (0.0, 2.3654e-05, 1.8523e-08, 3.1479e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (76.63, 1.95, 1.8061),  # 1
        (16.233, 5.18, None),
        (-38.05, 1.4, 1.8042),
        (25.34, 6.43, 1.53172),
        (-15.821, 0.8, None),  # 5
        (-13.675, 1.35, 1.8042),
        (-42.834, 0.2, None),
        (385.316, 3.04, 1.78472),
        (-30.519, d9, None),
        (-17.384, 1.35, 1.755),  # 10
        (-25.782, 0.2, None),
        (-997.675, 2.17, 1.497),
        (-54.619, d13, None),
        (24.103, 5.76, 1.497),
        (-54.848, 5.75, None),  # 15
        (-37.753, 2.0, 1.801),
        (-66.899, 8.26, None),
        (-245.037, 3.44, 1.6398),
        (-28.535, 0.2, None),
        (-985.783, 3.0, 1.8061),  # 20
        (18.506, 6.77, 1.497),
        (-41.506, d22, None),
        (INF, 3.0, 1.48745),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548379B2/table-1")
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
