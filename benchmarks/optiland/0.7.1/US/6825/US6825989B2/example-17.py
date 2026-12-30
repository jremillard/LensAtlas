"""Zoom lens, 17 elements, 7.272 to 74.699 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d18, d23, d26, d31
    1: (1.36006, 52.32231, 17.20275, 1.5, 6.17485, 2.4),
    2: (31.23645, 11.30384, 8.82296, 6.6171, 5.37142, 6.464),
    3: (59.54246, 1.70314, 1.02608, 16.48589, 6.3923, 3.369),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 3.5442e-06, -1.0145e-08, 4.1292e-11),
    19: (0.0, -2.3122e-05, -1.0925e-09, -1.264e-10),
    28: (0.0, -2.8818e-06, -5.4227e-09, -2.8339e-10),
}  # fmt: skip


def rows(d6, d14, d18, d23, d26, d31):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (84.5614, 2.6, 1.84666),  # 1
        (60.9235, 0.1, None),
        (60.9993, 7.75, 1.497),
        (411.318, 0.2, None),
        (69.8137, 5.85, 1.60311),  # 5
        (273.9185, d6, None),
        (326.8029, 1.8, 1.816),
        (18.4614, 5.8823, None),
        (-86.8945, 1.1, 1.734),
        (32.9914, 5.221, None),  # 10
        (-30.1936, 1.2, 1.713),
        (31110.0, 0.15, None),
        (94.9186, 6.1767, 1.69895),
        (-27.0373, d14, None),
        (-754.3167, 0.8, 1.78472),  # 15
        (50.7584, 2.0, 1.68893),
        (699.9122, 0.7, None),
        (INF, d18, None),
        (19.3389, 5.5976, 1.497),
        (-64.3089, 0.1774, None),  # 20
        (36.809, 1.141, 1.8044),
        (15.756, 4.3, 1.497),
        (6909.3107, d23, None),
        (-213.9678, 0.9, 1.51633),
        (11.9504, 3.6757, 1.84666),  # 25
        (15.733, d26, None),
        (56.9085, 3.2663, 1.497),
        (-49.9335, 0.15, None),
        (48.3454, 5.3103, 1.60311),
        (-12.9112, 0.85, 1.84666),  # 30
        (-36.0617, d31, None),
        (INF, 16.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),  # 35
        (INF, 0.75, 1.51633),
        (INF, 1.24, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6825989B2/example-17")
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
