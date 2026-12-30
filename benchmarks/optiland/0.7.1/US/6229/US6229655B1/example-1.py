"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.96 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (13.009, 1.0, 6.342539),
    2: (6.374, 2.559, 6.342778),
    3: (1.5, 4.786, 6.343052),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00021447, 5.0169e-06, 1.4584e-07),
    12: (0.0, -0.0020572, -4.2994e-06, -3.2617e-06),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.333, 0.779, 1.85),  # 1
        (6.007, 1.94, None),
        (17.418, 1.4, 1.5251),
        (6.396, 1.895, None),
        (7.432, 1.763, 1.84666),  # 5
        (10.246, d6, None),
        (INF, 1.5, None),
        (5.989, 1.829, 1.7545),
        (-125.715, 1.268, None),
        (-12.153, 0.635, 1.75),  # 10
        (9.023, 0.447, None),
        (13.01, 2.293, 1.5251),
        (-6.778, d13, None),
        (INF, 3.4, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-1")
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
