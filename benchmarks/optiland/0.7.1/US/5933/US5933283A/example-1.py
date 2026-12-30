"""Zoom lens, 10 elements, 1 to 10.01 mm, f/1.85 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.17, 2.48, 1.35, 0.717485),
    2: (1.63, 1.02, 0.51, 1.568183),
    3: (2.53, 0.12, 1.36, 0.739648),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-1.12681, 0.00306172, -0.000926342),
    16: (-1.25939, 0.0182396, 0.00168665),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (10.168, 0.17, 1.846659),  # 1
        (3.618, 1.2, 1.696797),
        (-23.963, 0.04, None),
        (3.274, 0.64, 1.772499),
        (9.385, d5, None),  # 5
        (9.119, 0.12, 1.882997),
        (0.886, 0.47, None),
        (-1.285, 0.12, 1.603112),
        (1.367, 0.47, 1.846659),
        (-20.061, d10, None),  # 10
        (1.317, 0.66, 1.6691),
        (-9.175, 0.17, None),
        (INF, 0.2, None),
        (1.673, 0.12, 1.922862),
        (0.975, d15, None),  # 15
        (1.587, 0.61, 1.583126),
        (-1.913, 0.12, 1.846659),
        (-4.587, 0.18, None),
        (INF, 0.85, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933283A/example-1")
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
