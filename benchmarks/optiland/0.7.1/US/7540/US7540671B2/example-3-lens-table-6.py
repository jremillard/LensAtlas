"""Zoom lens, 6 elements, 4.4 to 8.8 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (3.26, 1.88, 0.75206),
    2: (1.43, 3.18, 0.733496),
    3: (0.14, 4.99, 0.715075),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.615, -0.00130227, 0.0, 0.0, 0.0),
    5: (-3.406, -0.00394764, -0.000790797, 0.000203424, -0.000131727),
    11: (-0.035, 0.00345595, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-6.951, 0.6, 1.6779),  # 1
        (6.574, 0.64, 1.84666),
        (15.485, d3, None),
        (INF, 0.1, None),
        (4.706, 0.69, 1.6935),  # 5
        (-6.848, 0.17, None),
        (6.792, 0.92, 1.8061),
        (-2.029, 0.6, 1.68893),
        (2.447, d9, None),
        (-5.488, 0.77, 1.68893),  # 10
        (-3.434, 1.78, None),
        (INF, 0.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-3-lens-table-6")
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
