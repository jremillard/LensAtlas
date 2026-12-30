"""Zoom lens, 8 elements, 100 to 197.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (129.08, 148.412084),
    2: (83.05, 165.127491),
    3: (4.85, 221.352447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.1862e-08, -1.393e-11, 1.276e-15, -4.8728e-19),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (533.52, 11.42, 1.49171),  # 1
        (90.51, 28.45, None),
        (386.78, 11.42, 1.49171),
        (84.96, 24.9, None),
        (107.91, 15.73, 1.69895),  # 5
        (204.89, d6, None),
        (198.56, 9.92, 1.60311),
        (-997.17, 0.61, None),
        (87.26, 12.14, 1.51633),
        (291.14, 11.84, None),  # 10
        (94.15, 11.49, 1.51633),
        (359.69, 3.83, None),
        (-295.94, 16.58, 1.80518),
        (74.85, 5.18, None),
        (616.99, 14.22, 1.6668),  # 15
        (-99.5, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4400064A/example-5")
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
