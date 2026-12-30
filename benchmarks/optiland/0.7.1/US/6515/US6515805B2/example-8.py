"""Zoom lens, 3 elements, 2 to 5.9 mm, f/3 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.1  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (10.798, 1.555, 0.2988001),
    2: (3.063, 2.553, 0.2986182),
    3: (0.7, 3.431, 0.2984549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0044973, -0.00026168, 5.924e-06, -2.9627e-08),
    2: (0.0, 0.0041154, -0.0002947, -5.4518e-06, 5.5793e-07),
    4: (0.0, -0.005668, -0.0040373, 0.0012631, -0.0003307),
    5: (0.0, 0.077193, -0.39785, 1.4503, -1.9088),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-9.035, 1.0, 1.522),  # 1
        (8.151, d2, None),
        (INF, 0.1, None),
        (2.08, 3.748, 1.51728),
        (-34.196, d5, None),  # 5
        (INF, 1.0, 1.5168),
        (INF, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515805B2/example-8")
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
