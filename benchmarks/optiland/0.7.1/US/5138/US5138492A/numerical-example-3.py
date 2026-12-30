"""Video lens, 10 elements, 1 to 5.7 mm, f/2.05 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.2, 2.0, 0.8, 0.6010152),
    2: (1.34, 0.86, 0.34, 1.056349),
    3: (2.01, 0.19, 0.8, 0.6066878),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.057575, 0.0095912, -0.037113),
    17: (0.0, -0.049166, 0.083806, -0.46376),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (13.1045, 0.1385, 1.80518),  # 1
        (3.1293, 0.5692, 1.60311),
        (-9.1395, 0.0308, None),
        (2.4703, 0.3385, 1.7725),
        (6.9013, d5, None),  # 5
        (15.9429, 0.0923, 1.7859),
        (0.817, 0.3674, None),
        (-1.2363, 0.0769, 1.51742),
        (1.2363, 0.2923, 1.84666),
        (-137.6828, d10, None),  # 10
        (INF, 0.1846, None),
        (1.5341, 0.4154, 1.58313),
        (-13.3777, d13, None),
        (2.0691, 0.0769, 1.84666),
        (0.939, 0.0366, None),  # 15
        (1.1207, 0.5231, 1.58313),
        (-2.4869, 0.7692, None),
        (INF, 0.8615, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138492A/numerical-example-3")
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
