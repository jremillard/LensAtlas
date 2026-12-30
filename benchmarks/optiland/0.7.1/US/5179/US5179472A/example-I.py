"""Zoom lens, 11 elements, 5.755 to 42.755 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d12, d20
    1: (0.5, 13.5, 7.5, 6.027567),
    2: (12.5, 1.5, 7.5, 6.03031),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.0612199, -6.941958e-05, -1.590088e-06, 7.273377e-09),
    13: (-2.02458, -6.088017e-06, -1.647785e-08, 3.198951e-12),
}  # fmt: skip


def rows(d5, d10, d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (44.263, 1.1, 1.81264),  # 1
        (20.273, 5.47, 1.59143),
        (-70.547, 0.2, None),
        (15.444, 3.36, 1.59143),
        (44.457, d5, None),  # 5
        (71.425, 0.72, 1.83929),
        (6.965, 2.48, None),
        (-8.291, 0.72, 1.7762),
        (6.279, 2.18, 1.81264),
        (-59.579, d10, None),  # 10
        (14.669001, 2.5, 1.59143),
        (-83.488, d12, None),
        (11.051, 3.0, 1.59143),
        (-22.741, 0.5, None),
        (59.214, 0.72, 1.81264),  # 15
        (8.386, 0.48, None),
        (10.911, 2.9, 1.59143),
        (-43.016, 0.0, None),
        (INF, 6.4, 1.51825),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5179472A/example-I")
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
