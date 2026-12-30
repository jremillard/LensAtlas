"""Zoom lens, 11 elements, 1 to 1.4774 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.051  # no value depends on it

POSITIONS = {  # d8, d22
    1: (0.84564, 1.523088),
    2: (0.4872, 1.647453),
    3: (0.0214, 1.883743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.029469, 0.0013667, -4.2675e-05, 0.00083883),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (3.31247, 0.10334, 1.62299),  # 1
        (1.01729, 0.53234, None),
        (2.85951, 0.12401, 1.64769),
        (5.63059, 0.02067, None),
        (5.71514, 0.0744, 1.62299),  # 5
        (0.91837, 0.19381, None),
        (1.01447, 0.16948, 1.744),
        (1.77327, d8, None),
        (2.23411, 0.09218, 1.60311),
        (19.2399, 0.0124, None),  # 10
        (1.34674, 0.11161, 1.60311),
        (6.4384, 0.17223, None),
        (INF, 0.11901, None),
        (2.51286, 0.13173, 1.60311),
        (-2.15943, 0.07998, None),  # 15
        (-0.84421, 0.11574, 1.62007),
        (1.54786, 0.06452, None),
        (-2.5217, 0.04134, 1.80518),
        (6.0344, 0.12401, 1.713),
        (-0.9166, 0.02067, None),  # 20
        (-5.97822, 0.10334, 1.7725),
        (-1.61916, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159865A/embodiment-ii")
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
