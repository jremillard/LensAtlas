"""Zoom lens, 14 elements, 28.84 to 101.49 mm, f/3.8 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d26
    1: (7.01, 2.6, 11.91, 6.999789),
    2: (2.78, 12.83, 5.81, 22.64976),
    3: (0.2, 23.25, 0.75, 49.11244),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (-0.2876, 1.41e-05, -3.293e-08, -1.524e-09),
}  # fmt: skip


def rows(d6, d11, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-97.4, 1.3, 1.7725),  # 1
        (31.81, 1.16, None),
        (55.44, 1.2, 1.713),
        (28.39, 0.88, None),
        (28.0, 2.6, 1.80518),  # 5
        (109.66, d6, None),
        (32.52, 0.9, 1.84666),
        (17.67, 2.5, 1.48749),
        (95.9, 0.3, None),
        (30.71, 2.8, 1.618),  # 10
        (-50.14, d11, None),
        (-17.18, 0.87, 1.64769),
        (-66.48, 1.1, None),
        (INF, 1.1, None),
        (-121.4, 0.8, 1.48749),  # 15
        (28.56, 2.68, 1.84666),
        (-46.26, 3.2, None),
        (43.2, 1.1, 1.84666),
        (12.23, 5.6, 1.58313),
        (-22.17, d20, None),  # 20
        (-48.29, 3.6, 1.84666),
        (-19.52, 0.15, None),
        (-22.6, 1.3, 1.8061),
        (-218.09, 3.56, None),
        (-20.01, 1.5, 1.7859),  # 25
        (-415.6, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-1")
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
