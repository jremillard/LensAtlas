"""Zoom lens, 11 elements, 5.687 to 42.753 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d12, d20
    1: (0.5, 13.5, 7.5, 6.032825),
    2: (12.5, 1.5, 7.5, 6.046223),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.065024, -8.679398e-05, -1.563098e-06, 7.274023e-09),
    17: (-0.2535523, -0.0003876448, -1.517197e-06, -2.053923e-08),
}  # fmt: skip


def rows(d5, d10, d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (41.616, 1.1, 1.81264),  # 1
        (19.942, 5.52, 1.59143),
        (-73.124, 0.2, None),
        (15.998, 3.26, 1.59143),
        (47.91, d5, None),  # 5
        (71.416, 0.72, 1.83929),
        (7.072, 2.38, None),
        (-8.842, 0.72, 1.7762),
        (5.91, 2.22, 1.81264),
        (-134.696, d10, None),  # 10
        (12.6515, 2.5, 1.59143),
        (INF, d12, None),
        (9.862, 3.0, 1.67341),
        (-20.847, 0.5, None),
        (-19.857, 0.72, 1.81264),  # 15
        (10.744, 0.48, None),
        (12.404799, 2.9, 1.59143),
        (-17.061, 0.0, None),
        (INF, 6.4, 1.51825),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5179472A/example-II")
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
print(json.dumps(out))
