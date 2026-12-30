"""Zoom lens, 5 elements, 39.1 to 58.2 mm, f/4.8 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (8.4864, 12.016363),
    2: (5.5804, 20.619998),
    3: (3.2, 31.104511),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.2414, 0.00013474, 5.924e-07, 7.5852e-10, 3.1983e-10),
    7: (0.0, 8.0691e-05, 7.4704e-08, 1.3882e-08, 0.0),
    8: (-2.1257, -6.6285e-05, 6.5601e-07, -4.5874e-08, 4.0598e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (54.7616, 2.0, 1.49216),  # 1
        (52.9242, 1.999, None),
        (72.9627, 1.6, 1.5927),
        (17.5841, 9.104, 1.48749),
        (-12.469, 0.8, None),  # 5
        (INF, d6, None),
        (-30.5323, 3.085, 1.49216),
        (-24.0804, 4.922, None),
        (-8.071, 1.886, 1.48749),
        (-32.6435, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386321A/example-4")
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
