"""Zoom lens, 6 elements, 39.02 to 69.05 mm, f/5.4 to 9.5. Optiland 0.7.1.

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
    1: (11.45, 12.954015),
    2: (6.93, 27.089956),
    3: (4.01, 43.260409),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.53539, -0.00010701, -4.9724e-07, 0.0),
    3: (0.89031, 7.1121e-05, -1.1869e-07, 0.0),
    8: (0.0, 5.0685e-05, 1.5302e-07, 3.4529e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (35.727, 1.5, 1.583),  # 1
        (25.259, 2.0, None),
        (-13.0, 1.5, 1.492),
        (-14.808, 3.0, None),
        (37.908, 0.8, 1.62004),  # 5
        (15.625, 3.0, 1.51633),
        (-14.475, d7, None),
        (-38.402, 3.8, 1.583),
        (-22.163, 4.58, None),
        (-10.46, 1.2, 1.65844),  # 10
        (-60.305, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-2")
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
