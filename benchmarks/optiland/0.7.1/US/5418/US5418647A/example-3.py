"""Zoom lens, 6 elements, 39.01 to 58.98 mm, f/5.4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.31, 14.722524),
    2: (6.7, 23.47871),
    3: (4.63, 33.970491),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -8.5e-05, -9.5e-07, 0.0),
    4: (0.0, 8.5e-05, 9.5e-07, 0.0),
    9: (0.0, -8.1359e-05, -6.2893e-07, -1.1203e-08),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (20.0, 1.5, 1.583),  # 1
        (18.0, 1.8, None),
        (-18.0, 1.5, 1.583),
        (-20.0, 3.0, None),
        (125.94, 0.8, 1.6727),  # 5
        (22.226, 3.0, 1.51633),
        (-10.993, d7, None),
        (-28.401, 2.8, 1.583),
        (-15.595, 3.83, None),
        (-8.866, 1.2, 1.65844),  # 10
        (-67.663, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-3")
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
