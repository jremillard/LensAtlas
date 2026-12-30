"""Zoom lens, 6 elements, 6.27 to 18.26 mm, f/3.39 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (12.37, 2.75, 3.59),
    2: (5.07, 2.64, 6.53),
    3: (0.63, 2.71, 11.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000308658, -1.76184e-05, 4.9315e-07, -4.70815e-08),
    6: (-0.273, -0.000417703, 1.73031e-05, -4.52094e-06, 2.69291e-07),
    11: (0.0, -0.00101531, -0.000181385, 1.37151e-05, 1.33887e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (35.218, 1.0, 1.883),  # 1
        (5.195, 1.6, None),
        (7.658, 1.57, 1.83297),
        (16.048, d4, None),
        (INF, 0.0, None),  # 5
        (3.663, 2.05, 1.68754),
        (-31.727, 0.5, 1.77797),
        (3.415, 0.41, None),
        (6.275, 1.49, 1.73261),
        (-13.793, d10, None),  # 10
        (-8.238, 1.0, 1.66701),
        (-51.089, d12, None),
        (INF, 0.84, 1.53996),
        (INF, 0.26, None),
        (INF, 0.49, 1.51633),  # 15
        (INF, 0.59, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7339745B2/example-4")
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
