"""Zoom lens, 16 elements, 18.55 to 130.88 mm, f/3.61 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d20, d28
    1: (2.02, 21.83, 8.0, 39.734065),
    2: (24.48, 9.26, 3.15, 60.584105),
    3: (42.45, 1.4, 1.0, 84.767426),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.65, 1.39e-05, -1.777e-08, 3.77e-11, 1.991e-13, 0.0),
    23: (-2.58, -3.908e-05, -5.932e-08, -1.096e-09, 1.064e-11, -4.813e-14),
}  # fmt: skip


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (231.944, 1.3, 1.84666),  # 1
        (74.914, 7.0, 1.72916),
        (-336.238, 0.1, None),
        (50.581, 4.0, 1.7725),
        (90.934, d5, None),  # 5
        (82.549, 0.15, 1.5342),
        (61.894, 0.9, 1.83481),
        (14.469, 6.59, None),
        (-29.098, 0.9, 1.7725),
        (47.579, 0.13, None),  # 10
        (34.238, 4.9, 1.84666),
        (-34.238, 1.52, None),
        (-20.322, 0.9, 1.7725),
        (-67.571, d14, None),
        (INF, 1.0, None),  # 15
        (26.805, 0.9, 1.83481),
        (17.324, 4.55, 1.56883),
        (-58.043, 0.97, None),
        (-25.354, 0.9, 1.834),
        (-44.571, d20, None),  # 20
        (20.757, 6.96, 1.497),
        (-38.65, 1.3, None),
        (43.045, 0.15, 1.5342),
        (81.914, 0.9, 1.834),
        (22.942, 3.64, None),  # 25
        (167.578, 1.96, 1.51742),
        (28.587, 5.32, 1.497),
        (-55.422, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8730588B2/example-2")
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
