"""Zoom lens, 10 elements, 4.35 to 42.336 mm, f/1.856 to 2.529. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.8, 13.26, 5.126, 2.01, 3.550448),
    2: (9.655, 4.405, 1.24, 5.895, 3.52062),
    3: (12.17, 1.89, 4.226, 2.91, 3.536857),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.531027, -0.000126176, -5.03169e-06, 2.8753e-07, -9.16376e-10),
    12: (-9.56058, 0.00011368, -6.44825e-06, 4.13744e-07, -1.72856e-09),
    17: (-4.14909, 0.000268819, 6.51502e-06, -1.0638e-07, -4.69431e-10),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (36.597, 0.9, 1.80518),  # 1
        (16.852, 4.9, 1.58913),
        (-65.769, 0.12, None),
        (14.11, 2.7, 1.60311),
        (41.278, d5, None),  # 5
        (41.278, 0.6, 1.7725),
        (5.056, 1.91, None),
        (-6.093, 0.8, 1.66547),
        (6.093, 1.79, 1.79927),
        (136.868, d10, None),  # 10
        (7.326, 2.8, 1.60602),
        (-17.508, 0.91, None),
        (44.011, 0.7, 1.80518),
        (10.288, d14, None),
        (9.401, 0.8, 1.84666),  # 15
        (6.0, 2.9, 1.60602),
        (-20.386, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5396367A/embodiment-4")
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
