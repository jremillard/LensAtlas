"""Zoom lens, 8 elements, 6 to 18.11 mm, f/2.55 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (19.86, 5.75, 1.0, 2.567234),
    2: (8.17, 7.4, 7.1, 2.561035),
    3: (0.99, 1.17, 18.5, 2.555933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000292144, -4.99251e-06, 2.83519e-08, -1.67831e-09),
    10: (0.0, -0.000321502, -9.29779e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (29.524, 0.8, 1.696797),  # 1
        (7.807, 1.66, None),
        (14.035, 0.8, 1.583126),
        (8.029, 3.78, None),
        (13.601, 1.58, 1.846659),  # 5
        (22.139, d6, None),
        (8.013, 2.08, 1.834807),
        (20.191, 1.33, None),
        (INF, 0.5, None),
        (7.936, 1.47, 1.7433),  # 10
        (46.561, 0.7, 1.84666),
        (5.622, d12, None),
        (14.854, 1.64, 1.48749),
        (-93.063, d14, None),
        (10.054, 2.3, 1.48749),  # 15
        (42.759, 2.0, None),
        (INF, 2.61, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-3")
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
