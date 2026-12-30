"""Zoom lens, 15 elements, 22.5 to 312 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (0.899, 26.777, 4.398, 5.0, 31.32776),
    2: (33.111, 13.862, 1.437, 17.636, 52.33823),
    3: (59.391, 0.7, 0.198, 15.551, 62.35997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 2.2917e-06, -2.2836e-08, 7.551e-10, -9.6274e-12, 6.7169e-14, -2.4702e-16, 3.7318e-19),
    15: (0.0, -2.4149e-06, -1.7275e-08, 1.5289e-10, 1.4656e-12, -1.4069e-14, 0.0, 0.0),
    25: (0.0, -7.2345e-06, -6.4833e-09, -8.7712e-09, -8.1898e-12, 7.9533e-13, 2.1851e-14, -2.7542e-16),
    26: (0.0, 7.0463e-05, 3.0519e-07, -1.0149e-08, -4.1997e-11, 2.0979e-12, 1.631e-14, -3.3318e-16),
    29: (0.0, -4.8841e-07, -3.716e-09, -1.05e-10, 3.5226e-13, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (100.707, 1.6, 1.834),  # 1
        (53.5, 7.8, 1.4931),
        (-1206.52, 0.1, None),
        (52.54, 6.5, 1.4931),
        (387.306, d5, None),  # 5
        (73.079, 1.0, 1.8042),
        (15.683, 6.93, None),
        (-40.462, 1.0, 1.7545),
        (69.678, 0.1, None),
        (28.716, 3.44, 1.75),  # 10
        (-35.706, 1.1, None),
        (-24.416, 1.0, 1.7545),
        (94.533, d13, None),
        (INF, 0.1, None),
        (19.493, 4.1, 1.48749),  # 15
        (-74.56, 0.1, None),
        (19.077, 3.527, 1.48749),
        (2044.363, 1.546, None),
        (-36.938, 1.0, 1.80741),
        (33.157, d20, None),  # 20
        (21.455, 3.93, 1.5168),
        (-46.318, 0.1, None),
        (179.187, 2.04, 1.75),
        (-38.788, 1.5, None),
        (-51.159, 1.0, 1.834),  # 25
        (26.15, 0.1, None),
        (14.706, 1.0, 1.48749),
        (15.197, d28, None),
        (20.904, 1.645, 1.713),
        (23.686, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973854A/embodiment-7")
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
