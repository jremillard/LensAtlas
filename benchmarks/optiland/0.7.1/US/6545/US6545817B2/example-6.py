"""Projector zoom lens, 11 elements, 17 to 14.4 mm, f/2.36 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d10, d14, d24
    1: (5.007, 10.868, 7.417, 9.016505),
    2: (6.987, 11.332, 4.973, 9.016583),
    3: (10.68, 10.864, 1.748, 9.01664),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.64645, 5.2672e-06, -1.7983e-08, 5.9083e-11, -8.358e-14),
}  # fmt: skip


def rows(d6, d10, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (57.432, 3.0, 1.5168),  # 1
        (26.599, 3.918, None),
        (26.88, 4.0, 1.5251),
        (17.0, 12.385, None),
        (62.713, 2.0, 1.5168),  # 5
        (23.365, d6, None),
        (30.942, 6.727, 1.7552),
        (2403.095, 0.3, None),
        (17.895, 6.566, 1.62041),
        (10.383, d10, None),  # 10
        (INF, 1.586, None),
        (46.264, 3.0, 1.7552),
        (22.335, 8.0, 1.5168),
        (-16.372, d14, None),
        (-23.15, 2.0, 1.7552),  # 15
        (59.938, 2.252, None),
        (-89.916, 4.479, 1.62041),
        (-28.43, 0.3, None),
        (119.51, 5.945, 1.62041),
        (-54.023, 0.3, None),  # 20
        (52.896, 7.932, 1.717),
        (-75.484, 2.0, None),
        (INF, 21.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545817B2/example-6")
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
