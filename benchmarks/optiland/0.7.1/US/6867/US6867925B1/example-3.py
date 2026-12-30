"""Zoom lens for a video or digital camera, 13 elements, 4.4 to 30 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d24, d28
    1: (0.5, 33.48, 6.38, 0.0022),
    2: (10.72, 13.17, 12.13, 0.0008),
    3: (21.41, 3.5, 19.57, -0.0083),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-10.129, 3.0018e-05, 5.724e-07, -2.0695e-08, 1.5949e-10),
}  # fmt: skip


def rows(d5, d13, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (54.559, 1.0, 1.80518),  # 1
        (31.612, 3.8, 1.6968),
        (218.389, 0.2, None),
        (32.697, 2.5, 1.60311),
        (80.198, d5, None),  # 5
        (42.769, 0.6, 1.72916),
        (7.997, 3.2, None),
        (39.612, 0.6, 1.6968),
        (11.087, 2.0, None),
        (-144.82, 0.6, 1.6968),  # 10
        (17.423, 1.5, None),
        (15.586, 2.2, 1.80518),
        (94.751, d13, None),
        (15.986, 3.0, 1.6935),
        (-57.121, 0.2, None),  # 15
        (12.1, 3.6, 1.6968),
        (-15.584, 0.6, 1.834),
        (12.324, 1.5, None),
        (26.266, 1.0, 1.80518),
        (11.35, 1.0, None),  # 20
        (50.812, 2.0, 1.48749),
        (-15.132, 3.5, None),
        (19.412, 1.8, 1.48749),
        (-108.863, d24, None),
        (INF, 1.75, 1.5488),  # 25
        (INF, 0.2, None),
        (INF, 1.75, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867925B1/example-3")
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
