"""Zoom lens, 10 elements, 6.68 to 50.4 mm, f/1.63 to 1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (26.543, 1.5, 8.4, 6.0, 5.561662),
    2: (13.773, 14.269, 6.057, 8.343, 5.561583),
    3: (1.0, 27.042, 9.01, 5.39, 5.560789),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 6.4988e-05, -1.111e-06, 7.3647e-09),
    20: (0.0, 0.00041342, -1.3176e-06, 1.6445e-07),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (59.172, 1.7, 1.84666),  # 1
        (31.153, 5.1, 1.691),
        (291.6, 0.1, None),
        (31.175, 3.3, 1.691),
        (88.623, d5, None),  # 5
        (71.429, 1.0, 1.7725),
        (10.066, 3.6, None),
        (-27.794, 1.0, 1.7725),
        (13.477, 1.4, None),
        (17.486, 2.8, 1.7552),  # 10
        (-92.197, d11, None),
        (INF, d12, None),
        (12.307, 4.3, 1.60311),
        (111.007, 0.1, None),
        (12.109, 3.2, 1.67),  # 15
        (42.779, 0.5, None),
        (362.989, 1.4, 1.84666),
        (11.964, 1.4, None),
        (13.755, 2.2, 1.58913),
        (98.522, d20, None),  # 20
        (INF, 4.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-34")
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
