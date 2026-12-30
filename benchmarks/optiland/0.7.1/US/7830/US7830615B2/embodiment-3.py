"""Zoom lens, 8 elements, 10.67 to 30.73 mm, f/2.88 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d12, d14, d16
    1: (20.035, 7.244, 5.2, 1.341837),
    2: (8.568, 15.961, 4.571, 1.280749),
    3: (2.0, 29.162, 3.192, 1.339597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.000120163, -2.6847e-07, -2.92205e-09, -5.80228e-11),
    7: (0.0, -0.000103215, -4.05742e-07, -8.95031e-08, 1.77523e-09),
    12: (0.0, 0.000276128, 1.26262e-05, -1.12894e-06, 3.27515e-08),
    13: (0.0, 7.91571e-05, -1.51823e-07, -3.56747e-09, -1.73138e-11),
    14: (0.0, 0.000160709, -9.84738e-07, -3.08422e-09, 1.65006e-12),
}  # fmt: skip


def rows(d5, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (245.177, 0.95, 1.883),  # 1
        (12.18, 0.1, 1.5342),
        (10.537, 3.63, None),
        (18.609, 3.0, 1.84666),
        (53.037, d5, None),  # 5
        (INF, 0.5, None),
        (9.385, 3.617, 1.85135),
        (-12.166, 0.636, 1.6398),
        (11.213, 0.474, None),
        (9.78, 1.238, 2.00069),  # 10
        (4.83, 2.135, 1.6935),
        (9.439, d12, None),
        (39.886, 3.36, 1.6935),
        (-30.752, d14, None),
        (INF, 1.8, 1.51872),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7830615B2/embodiment-3")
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
