"""Zoom lens, 7 elements, 7.06 to 20.1 mm, f/1.96 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (13.77, 7.59, 0.79, 0.495494),
    2: (6.15, 8.07, 4.28, 0.487629),
    3: (1.15, 12.02, 6.5, 0.486989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000478485, -2.71492e-05, 8.50633e-07, -1.21986e-08, 7.2001e-11),
    2: (0.0, 0.000248666, -2.59409e-05, -1.25078e-07, 2.89371e-08, -5.65562e-10),
    7: (0.0, -0.000398997, -8.90933e-07, -2.60573e-08, -9.58774e-10, 0.0),
    8: (0.0, 0.000476749, -2.35319e-06, 5.30018e-08, 0.0, 0.0),
    13: (0.0, 0.000122023, -3.67055e-05, 5.84669e-06, -3.87348e-07, 9.48144e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (16.729, 0.72, 1.81474),  # 1
        (6.464, 3.52, None),
        (11.169, 1.67, 1.84666),
        (42.179, 1.39, None),
        (-11.183, 0.6, 1.713),  # 5
        (-218.787, d6, None),
        (6.828, 2.63, 1.56907),
        (-17.616, 1.0, None),
        (10.138, 0.67, 1.92286),
        (5.946, 2.28, None),  # 10
        (-32.449, 1.37, 1.5168),
        (-8.425, d12, None),
        (-12.285, 0.8, 1.5247),
        (-23.623, d14, None),
        (INF, 0.64, 1.54892),  # 15
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626768B2/table-18")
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
