"""Zoom lens, 8 elements, 28.98 to 67.99 mm, f/5.7 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (11.62, 6.284516),
    2: (5.76, 22.71473),
    3: (2.24, 45.90798),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001582, 1.291e-06, 6.793e-09),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (57.49, 1.5, 1.62004),  # 1
        (204.61, 1.41, None),
        (-15.75, 1.28, 1.6691),
        (55.37, 2.06, None),
        (54.69, 2.65, 1.48749),  # 5
        (-18.73, 0.19, None),
        (42.69, 0.89, 1.84666),
        (24.85, 3.52, 1.48749),
        (-12.32, 0.7, None),
        (INF, d10, None),  # 10
        (-53.46, 3.88, 1.58144),
        (-13.66, 1.55, None),
        (-12.67, 1.2, 1.713),
        (-48.46, 2.85, None),
        (-15.53, 1.3, 1.713),  # 15
        (-90.34, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844725A/example-1")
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
