"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/4.65 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d6, d13, d14
    1: (9.525, 12.285, 0.0, 36.369652),
    2: (3.516, 8.009, 5.442, 38.702244),
    3: (2.0, 1.3, 13.98, 42.363413),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (0.0, -0.0001062, 6.6908e-06, -1.5344e-05, 1.2536e-07, 4.5048e-07, -5.8343e-08, -7.5656e-10, 1.3705e-10, 4.5626e-11, -3.4805e-12),
    10: (0.0, 0.0, 0.00019377, 0.0, -1.4866e-06, 0.0, -3.2963e-08, 0.0, 1.0987e-09, 0.0, -9.1364e-12),
    11: (0.0, 0.0, 0.00027738, 0.0, -1.421e-06, 0.0, 2.506e-08, 0.0, -5.2535e-10, 0.0, 6.9918e-12),
}  # fmt: skip


def rows(d5, d6, d13, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (24.349, 2.059, 1.78831),  # 1
        (10.769, 6.775, None),
        (26.28, 2.612, 1.80518),
        (51.745, 0.035, 1.5179),
        (28.097, d5, None),  # 5
        (INF, d6, None),
        (INF, 2.2, None),
        (12.937, 4.404, 1.60311),
        (-91.204, 3.712, None),
        (-21.47, 2.11, 1.84666),  # 10
        (858.222, 2.563, None),
        (-68.446, 2.548, 1.77551),
        (-24.982, d13, None),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
