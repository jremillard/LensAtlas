"""Zoom lens, 6 elements, 5.4 to 20.6 mm, f/2.95 to 5.17. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d9, d15
    1: (27.659, 1.203, 1.0, 0.9945384),
    2: (10.472, 1.124, 7.377, 0.9955379),
    3: (2.342, 1.059, 18.676, 0.9946585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00059643, 2.0229e-05, -2.3184e-07, 8.4402e-10),
    2: (0.0, -0.0010131, 9.6708e-06, 5.1386e-07, -1.1445e-08),
    5: (0.0, -0.00062295, 4.2687e-05, -3.7154e-06, 1.864e-07),
    6: (0.0, -0.00025588, 5.976e-05, -5.2924e-06, 2.7944e-07),
    12: (0.0, 0.00070969, -0.00026918, 2.5775e-05, -1.0884e-06),
    13: (0.0, 0.0031398, -0.00041392, 3.3785e-05, -1.3132e-06),
}  # fmt: skip


def rows(d2, d4, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-33.963, 1.2, 1.4931),  # 1
        (7.832, d2, None),
        (8.778, 2.602, 1.7545),
        (-28.962, d4, None),
        (-57.008, 0.8, 1.84666),  # 5
        (17.293, 0.959, None),
        (INF, 8.277, None),
        (18.935, 1.734, 1.7545),
        (-62.011, d9, None),
        (311.066, 0.8, 1.7985),  # 10
        (9.528, 0.285, None),
        (6.284, 2.98, 1.5251),
        (-722.778, 1.0, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042650B2/example-8")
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
