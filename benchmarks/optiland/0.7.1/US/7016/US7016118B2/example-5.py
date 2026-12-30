"""Zoom projection lens, 28.2 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20
    1: (9.05, 9.08, 0.77, 7.29, 0.65),
    2: (1.14, 9.33, 3.56, 6.42, 6.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1303, 1.148e-06, -7.51e-09, 2.845e-11, -3.198e-14),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (50.666, 1.8, 1.585),  # 1
        (19.90842, 8.65, None),
        (-119.715, 1.6, 1.524),
        (38.654, 0.9, None),
        (34.461, 3.71, 1.839),  # 5
        (92.514, d6, None),
        (53.338, 4.38, 1.839),
        (-360.527, 0.15, None),
        (53.074, 6.2, 1.839),
        (-37.461, 1.5, 1.854),  # 10
        (289.836, d11, None),
        (-861.091, 2.55, 1.489),
        (-54.636, d13, None),
        (48.701, 1.0, 1.518),
        (21.221, d15, None),  # 15
        (-14.003, 1.35, 1.854),
        (77.765, 7.74, 1.605),
        (-19.904, 0.15, None),
        (-677.154, 5.0, 1.839),
        (-42.833, d20, None),  # 20
        (89.967, 6.35, 1.839),
        (-76.622, 5.0, None),
        (INF, 30.03, 1.518),
        (INF, 2.829171, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016118B2/example-5")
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
print(json.dumps(out))
