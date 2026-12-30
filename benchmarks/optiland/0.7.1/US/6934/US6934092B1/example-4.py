"""Zoom lens, 4 elements, 1 to 2.57 mm, f/2.85 to 4.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d9, d11
    1: (4.2, 1.16, 0.51, 0.616964),
    2: (0.8, 0.39, 1.2, 0.61044),
    3: (0.44, 0.28, 1.39, 0.618095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.81994, 0.106357, -0.00327203, -0.00967866, 0.00257786),
    8: (-0.0707393, -0.0442876, -0.0975518, 0.588472, -1.46412),
    9: (43.0997, 0.29052, 0.279491, 2.3265, -5.61094),
}  # fmt: skip


def rows(d6, d7, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (2.676, 0.26, 1.696797),  # 1
        (1.51, 0.42, None),
        (2.624, 0.21, 1.693501),
        (1.148, 0.39, None),
        (1.666, 0.39, 1.698947),  # 5
        (3.315, d6, None),
        (INF, d7, None),
        (0.9, 1.28, 1.496999),
        (3.814, d9, None),
        (INF, 0.8, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-4")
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
