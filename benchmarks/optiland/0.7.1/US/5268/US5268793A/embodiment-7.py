"""Zoom lens, 9 elements, 52.3 to 5.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d11, d12, d17, d19
    1: (24.446, 1.5, 8.7, 1.5, 6.311245),
    2: (19.993, 5.953, 4.195, 6.005, 6.310472),
    3: (1.0, 24.946, 7.121, 3.079, 6.309942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 9.0216e-05, 5.6566e-07, -3.6594e-08, 1.0055e-09, -9.6558e-12),
    17: (0.0, 4.0553e-05, 6.7463e-06, -6.7594e-07, 3.35e-08, -6.0599e-10),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (44.213, 1.3, 1.8335),  # 1
        (27.29, 5.5, 1.6968),
        (491.961, 0.1, None),
        (26.398, 3.0, 1.6968),
        (46.159, d5, None),  # 5
        (33.89, 0.9, 1.7725),
        (6.438, 3.0, None),
        (-39.691, 0.9, 1.7725),
        (24.884, 1.0, None),
        (12.242, 2.0, 1.8335),  # 10
        (24.006, d11, None),
        (INF, d12, None),
        (13.165, 4.0, 1.60311),
        (-69.787, 5.5, None),
        (30.717, 0.9, 1.84666),  # 15
        (8.909, 5.0, 1.6968),
        (-37.742, d17, None),
        (INF, 3.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268793A/embodiment-7")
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
