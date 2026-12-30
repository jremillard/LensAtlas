"""Zoom lens, 11 elements, 5.1 to 29.5 mm, f/2.47 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 10.54, 5.02, 1.0, 4.197614),
    2: (6.229, 4.811, 2.671, 3.349, 4.189653),
    3: (10.54, 0.5, 0.2, 5.82, 4.200753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00058736, -3.7613e-05, 1.5455e-06, 0.0),
    10: (0.0, 0.00027038, -1.2672e-05, -5.2313e-07, 8.3144e-08),
    12: (0.0, -0.00010024, 2.2829e-05, -3.8887e-06, 2.4924e-07),
    14: (0.0, 7.9577e-05, 8.3193e-06, -1.2804e-06, 8.9044e-08),
    19: (0.0, 0.0010674, -8.3586e-05, 1.12e-06, 0.0),
    20: (0.0, 0.0029367, -3.2238e-05, 2.4911e-06, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (43.996, 0.8, 1.8335),  # 1
        (21.914, 3.302, 1.60311),
        (-73.535, 0.1, None),
        (13.657, 1.66, 1.713),
        (22.983, d5, None),  # 5
        (23.565, 0.65, 1.7725),
        (5.746, 3.043, None),
        (-7.343, 0.7, 1.7725),
        (8.3, 1.434, 1.84666),
        (-31.736, d10, None),  # 10
        (INF, 0.5, None),
        (10.624, 1.643, 1.6968),
        (-28.755, 0.6, 1.84666),
        (45.584, d14, None),
        (6.982, 2.727, 1.68828),  # 15
        (118.458, 0.1, None),
        (10.853, 1.772, 1.48749),
        (-61.268, 0.1, None),
        (-611.273, 1.0, 1.84666),
        (10.062, d20, None),  # 20
        (INF, 3.4, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101043A/example-1")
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
