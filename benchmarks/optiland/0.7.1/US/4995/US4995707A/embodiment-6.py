"""Zoom lens, 7 elements, 9 to 54 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d7, d9, d14
    1: (3.0, 10.432, 28.629, 26.974545),
    2: (24.585, 9.754, 7.722, 26.974609),
    3: (36.3, 3.852, 1.909, 26.974133),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.000104, -6.26e-08, -2.8412e-09),
    14: (0.0, 0.0002139, 8.4424e-07, 1.434e-08),
}  # fmt: skip


def rows(d5, d7, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (118.1254, 2.0, 1.80518),  # 1
        (46.2598, 8.4086, 1.60311),
        (-373.7051, 0.1046, None),
        (36.3301, 4.5, 1.70154),
        (103.0265, d5, None),  # 5
        (-24.8282, 0.6877, 1.883),
        (13.324, d7, None),
        (-37.8187, 1.5, 1.84666),
        (-16.876, d9, None),
        (INF, 10.2864, None),  # 10
        (-8.8223, 0.9, 1.84666),
        (-18.8043, 0.5693, None),
        (23.8366, 4.0, 1.60311),
        (-9.5885, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4995707A/embodiment-6")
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
