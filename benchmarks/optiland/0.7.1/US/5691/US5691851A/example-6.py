"""Zoom lens, 14 elements, 30.43 to 100 mm, f/3.7 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d5, d10, d11, d19, d25
    1: (1.5, 7.34, 2.58, 1.7, 12.55, 5.5055),
    2: (1.5, 7.34, 9.48, 5.52, 4.96, 24.008081),
    3: (4.73, 4.11, 21.6, 7.12, 0.8, 46.945709),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.397, 1.18e-05, 7.44e-08, -1.47e-09),
}  # fmt: skip


def rows(d3, d5, d10, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-677.46, 2.0, 1.80518),  # 1
        (-69.17, 1.2, 1.6968),
        (63.43, d3, None),
        (3704.92, 1.3, 1.65844),
        (45.6, d5, None),  # 5
        (32.6, 1.0, 1.84666),
        (22.08, 3.2, 1.48749),
        (-224.31, 0.3, None),
        (36.51, 2.7, 1.60311),
        (-122.67, d10, None),  # 10
        (INF, d11, None),
        (-17.93, 0.87, 1.64769),
        (-71.56, 2.0, None),
        (-228.0, 0.7, 1.48749),
        (44.17, 1.8, 1.84666),  # 15
        (-46.21, 5.17, None),
        (39.16, 1.1, 1.84666),
        (13.54, 5.6, 1.58313),
        (-22.09, d19, None),
        (-36.36, 3.6, 1.84666),  # 20
        (-18.73, 0.2, None),
        (-22.97, 1.3, 1.7859),
        (-161.56, 4.5, None),
        (-18.57, 1.5, 1.72916),
        (-232.78, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-6")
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
