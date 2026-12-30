"""Zoom lens, 4 elements, 36.09 to 49.69 mm, f/5.6 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (19.1, 9.856568),
    2: (10.9, 28.68865),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-1.3642, 1.6906e-05, -1.4206e-06),
    4: (10.526, 0.0002662, 0.0),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (33.7, 1.5, 1.583),  # 1
        (10.969, 0.6, None),
        (7.47, 3.0, 1.492),
        (16.55, 4.5, None),
        (-24.889, 5.0, 1.7725),  # 5
        (-12.581, d6, None),
        (-29.124, 2.6, 1.69895),
        (392.085, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5071235A/embodiment-7")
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
print(json.dumps(out))
