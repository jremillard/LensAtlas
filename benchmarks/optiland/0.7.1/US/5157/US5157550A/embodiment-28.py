"""Vari-focal lens, 6 elements, 7 to 21 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d7, d10, d11
    1: (29.833, 0.6, 0.8, 19.13612),
    2: (13.843, 10.846, 6.544, 19.13624),
    3: (2.994, 10.21, 18.029, 19.13659),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.00010633, 1.4749e-06),
    5: (0.0, 3.9726e-05, -5.9156e-07),
    8: (0.0, -9.5359e-06, 1.3027e-07),
}  # fmt: skip


def rows(d5, d7, d10, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (16.8825, 1.0, 1.72916),  # 1
        (7.4074, 4.6, None),
        (-38.8946, 1.0, 1.7725),
        (28.4674, 2.4, 1.80518),
        (-101.6261, d5, None),  # 5
        (26.6577, 2.8, 1.65844),
        (-661.1244, d7, None),
        (24.5819, 1.0, 1.80518),
        (10.905, 6.0, 1.6968),
        (-41.2706, d10, None),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5157550A/embodiment-28")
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
