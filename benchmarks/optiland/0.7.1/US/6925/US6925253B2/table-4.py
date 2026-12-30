"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.8, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (17.174, 4.512, 1.4, 2.436332),
    2: (6.932, 9.33, 1.446, 2.421358),
    3: (1.025, 17.718, 1.493, 2.407336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.352447, -0.000361595, -1.06755e-05, 3.65593e-07, -1.52518e-08),
    8: (-0.0916294, -0.000141292, -5.99004e-07, -2.10559e-07, 9.17323e-09),
    14: (0.0, 7.70937e-05, -5.76775e-06, 1.61394e-06, -1.34706e-07),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (14.509, 1.1, 1.7725),  # 1
        (5.731, 2.228, None),
        (49.402, 1.06, 1.60602),
        (8.567, 2.162, None),
        (13.079, 2.0, 1.74077),  # 5
        (63.33, d6, None),
        (INF, 1.0, None),
        (8.297, 2.0, 1.60602),
        (INF, 1.216, None),
        (9.349, 2.227, 1.6968),  # 10
        (40.37, 0.91, 1.80518),
        (5.412, 1.0, None),
        (14.782, 1.7, 1.60602),
        (-37.989, d14, None),
        (19.235, 1.56, 1.5168),  # 15
        (-152.973, d16, None),
        (INF, 2.26, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-4")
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
