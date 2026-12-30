"""Projection zoom lens, 15 elements, 1 to 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d16, d24, d28
    1: (0.711, 2.106, 0.136, 0.964, 0.022, 0.00167301),
    2: (0.321, 1.251, 1.154, 0.398, 0.813, -0.007727338),
    3: (0.22, 0.037, 1.683, 0.298, 1.701, -0.02253703),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.24655, -0.0234447, 0.399734, -0.235035, -0.038679, 0.0789696, 0.00173114, -0.0187743, -0.00389326, 0.00813871, -0.00190757),
    2: (-5.07447, -0.0193169, 0.305063, -0.217535, 0.0149264, 0.0206471, 0.00349502, -0.00357396, -0.00161202, 0.00285838, -0.00105097),
}  # fmt: skip


def rows(d7, d11, d14, d16, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (-2.219, 0.218, 1.491),  # 1
        (-2.321, 0.046, None),
        (-46.945, 0.094, 1.8081),
        (5.43, 0.085, 1.5163),
        (1.37, 0.662, None),  # 5
        (-2.308, 0.078, 1.497),
        (4.137, d7, None),
        (5.744, 0.343, 1.5955),
        (-4.007, 0.01, None),
        (4.983, 0.21, 1.6727),  # 10
        (-23.364, d11, None),
        (2.663, 0.177, 1.5673),
        (-3.372, 0.057, 1.8052),
        (-6.761, d14, None),
        (-2.6, 0.052, 1.5481),  # 15
        (3.057, d16, None),
        (6.293, 0.059, 1.804),
        (1.385, 0.377, 1.497),
        (-1.381, 0.044, None),
        (-1.101, 0.07, 1.834),  # 20
        (-31.62, 0.315, 1.497),
        (-1.476, 0.009, None),
        (7.767, 0.434, 1.497),
        (-1.67, d24, None),
        (6.995, 0.147, 1.8052),  # 25
        (-24.648, 1.732, None),
        (INF, 1.69, 1.5163),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8179606B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
