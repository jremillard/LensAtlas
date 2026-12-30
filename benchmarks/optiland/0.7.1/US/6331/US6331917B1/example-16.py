"""Zoom lens, 10 elements, 6.46 to 19 mm, f/2.03 to 2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18
    1: (1.0, 12.25, 7.87, 2.96, 7.211895),
    2: (7.29, 5.96, 4.72, 4.38, 8.932637),
    3: (11.76, 1.5, 1.35, 4.8, 11.890359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -4.84618e-05, -1.50477e-06, 6.27337e-08, -9.73311e-10),
    17: (0.0, -0.000124232, 4.55032e-06, -2.09257e-07, 3.76691e-09),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (45.399, 1.5, 1.84666),  # 1
        (30.45, 3.42, 1.7725),
        (73.068, 0.2, None),
        (30.537, 4.0, 1.60311),
        (114.998, d5, None),  # 5
        (37.983, 1.0, 1.8061),
        (7.134, 4.94, None),
        (-34.697, 0.95, 1.59551),
        (7.91, 3.74, 1.80518),
        (61.919, d10, None),  # 10
        (INF, d11, None),
        (20.148, 3.82, 1.58913),
        (-27.415, 0.2, None),
        (11.775, 5.0, 1.7725),
        (-16.598, 0.9, 1.74077),  # 15
        (7.678, d16, None),
        (14.447, 5.0, 1.58913),
        (-24.089, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6331917B1/example-16")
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
