"""Zoom lens, 7 elements, 39.164 to 102.013 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.4, 7.414715),
    2: (7.82, 31.988788),
    3: (2.5, 71.677632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (19.38562, -1.96417e-05, 1.65643e-07, -5.12288e-09, 4.99354e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.779, 2.11, 1.56732),  # 1
        (35.307, 1.94, None),
        (-16.278, 1.5, 1.835),
        (15.508, 5.0, 1.58913),
        (-18.152, 0.35, None),  # 5
        (54.081, 3.42, 1.58313),
        (-20.291, 0.5, None),
        (INF, d8, None),
        (-57.194, 2.96, 1.70154),
        (-19.941, 2.28, None),  # 10
        (-18.437, 1.5, 1.7433),
        (-481.7, 3.65, None),
        (-16.573, 1.8, 1.5168),
        (-44.162, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-14")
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
