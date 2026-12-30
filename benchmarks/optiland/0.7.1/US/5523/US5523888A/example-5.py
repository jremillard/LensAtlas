"""Zoom lens, 14 elements, 28.84 to 101.28 mm, f/3.7 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d26
    1: (7.57, 1.8, 12.37, 5.009523),
    2: (3.48, 11.38, 5.84, 21.255402),
    3: (0.61, 22.11, 0.67, 48.122713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.9971, 6.923e-06, -4.313e-08, -1.302e-09, 2.974e-13),
}  # fmt: skip


def rows(d6, d11, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-95.52, 1.3, 1.7725),  # 1
        (32.09, 1.15, None),
        (53.75, 1.2, 1.713),
        (28.12, 0.42, None),
        (27.91, 2.6, 1.80518),  # 5
        (105.55, d6, None),
        (34.52, 0.9, 1.84666),
        (18.13, 2.5, 1.48749),
        (91.8, 0.3, None),
        (29.06, 2.8, 1.618),  # 10
        (-50.01, d11, None),
        (INF, 1.4, None),
        (-16.92, 0.8, 1.64769),
        (-64.83, 1.1, None),
        (-103.91, 0.8, 1.48749),  # 15
        (27.47, 2.68, 1.84666),
        (-44.26, 3.43, None),
        (46.8, 1.1, 1.84666),
        (12.37, 5.6, 1.58313),
        (-21.95, d20, None),  # 20
        (-62.18, 3.6, 1.84666),
        (-20.46, 0.15, None),
        (-23.83, 1.3, 1.8061),
        (138.77, 5.31, None),
        (-17.74, 1.5, 1.7859),  # 25
        (-52.95, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-5")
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
