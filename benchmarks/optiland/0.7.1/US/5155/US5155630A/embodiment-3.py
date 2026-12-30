"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.97 to 1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (31.561, 2.1, 10.7, 7.0, 7.839983),
    2: (16.404, 17.257, 7.641, 10.059, 7.838849),
    3: (2.0, 31.661, 9.294, 8.406, 7.838636),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-3.2815, 0.00029195, -1.4455e-06, -2.5552e-10),
    10: (-48.511, -2.5784e-05, 8.7098e-09, -7.2676e-10),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (35.336, 1.7, 1.84666),  # 1
        (21.978, 1.9, None),
        (23.754, 5.9, 1.7725),
        (984.659, d4, None),
        (-56.18, 1.1, 1.7725),  # 5
        (9.852, 4.6, None),
        (20.512, 2.0, 1.84666),
        (41.367, d8, None),
        (INF, 1.7, None),
        (98.838, 2.6, 1.7725),  # 10
        (-41.688, d11, None),
        (57.913, 1.3, 1.84666),
        (14.404, 4.7, 1.713),
        (-23.1, d14, None),
        (INF, 6.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-3")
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
