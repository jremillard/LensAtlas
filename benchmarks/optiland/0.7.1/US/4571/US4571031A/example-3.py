"""Zoom lens, 13 elements, 28.686 to 78.598 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d23, d27
    1: (41.718, 0.39, 36.364254),
    2: (10.184, 4.605, 50.678064),
    3: (0.124, 8.05, 62.371382),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.1509e-06, 5.4967e-09, -1.519e-11, 3.8578e-14),
}  # fmt: skip


def rows(d10, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (43.451, 2.0, 1.7725),  # 1
        (23.418, 9.99, None),
        (97.864, 3.0, 1.49171),
        (97.928, 0.94, None),
        (151.89, 5.48, 1.70154),  # 5
        (-70.15, 1.9, None),
        (-55.63, 1.5, 1.883),
        (45.974, 1.93, None),
        (40.995, 3.41, 1.84666),
        (128.056, d10, None),  # 10
        (66.503, 2.29, 1.804),
        (-369.346, 0.15, None),
        (24.711, 3.05, 1.6968),
        (70.14, 0.15, None),
        (28.824, 2.23, 1.7725),  # 15
        (54.627, 2.0, None),
        (INF, 0.3, None),
        (288.438, 5.02, 1.84666),
        (16.957, 6.27, None),
        (82.983, 2.0, 1.58144),  # 20
        (-43.021, 0.15, None),
        (47.792, 1.34, 1.49831),
        (137.602, d23, None),
        (1673.303, 0.94, 1.7725),
        (36.88, 0.67, None),  # 25
        (45.218, 1.96, 1.5927),
        (245.173, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4571031A/example-3")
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
