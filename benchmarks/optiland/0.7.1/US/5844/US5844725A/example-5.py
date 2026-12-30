"""Zoom lens, 9 elements, 28.97 to 42.63 mm, f/5.6 to 8.6. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (12.02, 6.327711),
    2: (9.69, 11.220521),
    3: (2.74, 45.467893),
    4: (6.84, 20.025774),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.0001373, -1.032e-06, 0.0, 0.0),
    15: (0.0, 4.257e-05, 3.731e-07, -3.608e-09, 1.056e-10),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (45.61, 1.5, 1.6727),  # 1
        (92.81, 1.46, None),
        (-15.82, 1.42, 1.6779),
        (26.99, 0.49, None),
        (24.53, 3.68, 1.58313),  # 5
        (-11.0, 0.3, None),
        (-10.8, 1.02, 1.65844),
        (-19.77, 0.72, None),
        (39.16, 0.89, 1.84666),
        (20.94, 3.47, 1.51633),  # 10
        (-12.91, 0.64, None),
        (INF, d12, None),
        (-27.35, 3.64, 1.64769),
        (-12.69, 2.05, None),
        (-10.38, 1.2, 1.6691),  # 15
        (-18.04, 1.72, None),
        (-13.27, 1.3, 1.7725),
        (-92.35, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5844725A/example-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
