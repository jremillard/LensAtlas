"""Zoom lens, 10 elements, 21.42 to 29.48 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d19
    1: (7.55, 8.21, 8.141056),
    2: (4.53, 7.39, 11.601017),
    3: (2.43, 6.57, 15.057216),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.1e-06, 1.24e-07, -9.73e-10),
}  # fmt: skip


def rows(d4, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (181.65, 1.64, 1.804),  # 1
        (13.07, 5.82, None),
        (16.81, 3.28, 1.80518),
        (23.28, d4, None),
        (63.88, 3.15, 1.58313),  # 5
        (-23.56, 0.25, None),
        (18.49, 5.04, 1.6393),
        (-12.55, 1.89, 1.8061),
        (28.91, 1.39, None),
        (20.69, 1.13, None),  # 10
        (21.37, 3.32, 1.6968),
        (-26.39, 1.26, 1.80518),
        (18.26, 1.01, None),
        (227.69, 2.77, 1.6668),
        (-17.94, d15, None),  # 15
        (126.6, 3.15, 1.68893),
        (-47.91, 3.49, None),
        (-17.61, 1.51, 1.713),
        (-449.15, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-13")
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
