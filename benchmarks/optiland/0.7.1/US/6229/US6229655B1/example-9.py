"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.73 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (14.827, 1.0, 2.037785),
    2: (7.138, 2.921, 2.01504),
    3: (1.5, 5.663, 1.974123),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00024908, -6.2198e-08, 1.0295e-07),
    11: (0.0, 0.0039625, 0.00016585, 1.3563e-05),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (52.355, 1.1, 1.72677),  # 1
        (6.927, 3.324, None),
        (23.902, 1.94, 1.5834),
        (-100.448, d4, None),
        (INF, 1.5, None),  # 5
        (5.036, 3.339, 1.77742),
        (-12.586, 0.234, None),
        (-10.396, 0.8, 1.7985),
        (16.524, 0.74, None),
        (-7.142, 1.2, 1.5834),  # 10
        (-26.834, d11, None),
        (15.086, 2.096, 1.48749),
        (-14.941, 0.5, None),
        (INF, 3.4, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-9")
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
