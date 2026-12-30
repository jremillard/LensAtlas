"""Zoom lens, 11 elements, 28.79 to 77.2 mm, f/3.3 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d18, d19, d23
    1: (34.0, 0.5, 1.5, 2.0, 37.88459),
    2: (11.86, 0.5, 7.77, 11.77, 37.92054),
    3: (1.27, 0.5, 18.04, 22.08, 37.97897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 3.15e-05, 1.42e-07, 5.452e-10, 1.628e-11),
}  # fmt: skip


def rows(d8, d15, d18, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (91.78, 4.7, 1.51633),  # 1
        (19196.25, 0.2, None),
        (77.73, 1.5, 1.8061),
        (19.15, 9.5, None),
        (-117.62, 1.3, 1.62299),  # 5
        (53.44, 0.2, None),
        (30.49, 4.3, 1.76182),
        (101.37, d8, None),
        (17.82, 3.0, 1.6968),
        (36.69, 0.2, None),  # 10
        (18.53, 3.5, 1.834),
        (28.54, 1.3, None),
        (35.25, 1.2, 1.80518),
        (14.11, 3.5, None),
        (INF, d15, None),  # 15
        (30.85, 1.0, 1.69895),
        (13.31, 4.0, 1.60562),
        (-101.25, d18, None),
        (INF, d19, None),
        (-254.35, 1.3, 1.834),  # 20
        (45.73, 1.0, None),
        (56.22, 4.7, 1.57501),
        (-58.55, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991091A/example-2")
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
