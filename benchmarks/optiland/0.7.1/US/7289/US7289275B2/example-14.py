"""Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.58 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (20.79, 5.06, 3.58, 0.500551),
    2: (5.4, 15.84, 3.27, 0.502422),
    3: (1.96, 26.79, 2.8, 0.477471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.49618, 0.000875196, -3.59972e-07, 1.41022e-08, 3.46972e-10),
    8: (-0.433552, 0.000186343, 5.39556e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (28.388, 1.8, 1.882997),  # 1
        (5.087, 2.9, None),
        (9.529, 1.75, 1.92286),
        (16.168, d4, None),
        (INF, 0.1, None),  # 5
        (13.199, 1.5, 1.693501),
        (554.461, 0.1, None),
        (6.184, 2.25, 1.696797),
        (-18.358, 1.6, 1.901355),
        (5.115, 0.81, None),  # 10
        (22.733, 1.3, 1.719995),
        (-16.955, d12, None),
        (16.884, 1.6, 1.48749),
        (-49.68, d14, None),
        (INF, 1.0, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-14")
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
