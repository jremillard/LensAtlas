"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.54 to 1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.197, 1.592, 0.157, 0.026, 0.0105698),
    2: (0.622, 0.973, 0.91, 0.467, 0.01075304),
    3: (0.494, 0.674, 1.173, 0.632, 0.01041735),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-34.4435, 0.062832, 0.032251, -0.048965, -0.0066481, 0.021615, 0.00025003, -0.0027944),
    2: (-74.279, 0.090797, 0.046267, -0.11055, -0.013868, 0.064494, -0.0052814, -0.011319),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (32.385, 0.238, 1.491),  # 1
        (5.515, 0.745, None),
        (-2.658, 0.075, 1.6779),
        (1.899, d4, None),
        (-23.936, 0.195, 1.834),  # 5
        (-3.685, 0.005, None),
        (2.424, 0.255, 1.7725),
        (35.597, d8, None),
        (2.377, 0.242, 1.4875),
        (-7.234, d10, None),  # 10
        (-2.733, 0.052, 1.8467),
        (1.909, 0.072, None),
        (-20.328, 0.156, 1.6516),
        (-1.563, 0.088, None),
        (-0.851, 0.078, 1.7215),  # 15
        (3.17, 0.409, 1.6779),
        (-1.322, 0.01, None),
        (9.612, 0.289, 1.7552),
        (-2.593, d19, None),
        (3.635, 0.308, 1.6779),  # 20
        (-5.021, 0.69, None),
        (INF, 1.237, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
