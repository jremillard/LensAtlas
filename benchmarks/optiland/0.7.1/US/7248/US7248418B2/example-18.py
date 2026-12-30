"""Zoom lens, 10 elements, 6.3 to 22.7 mm, f/2.4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d9, d18, d20, d22
    1: (1.672, 10.421, 6.329, 0.2, 0.583258),
    2: (4.928, 3.328, 5.369, 4.997, 0.520288),
    3: (1.559, 0.1, 4.781, 12.182, 0.333074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -0.00088222, -2.4577e-05, -1.152e-06, -1.1257e-07),
    16: (0.0, 0.0014185, -8.4337e-05, 2.5229e-06, -1.2053e-07),
    18: (0.0, 0.00030022, 6.2597e-05, 1.2883e-06, -2.7774e-07),
}  # fmt: skip


def rows(d6, d9, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (17.853, 0.85, 1.9229),  # 1
        (9.459, 2.345, None),
        (INF, 10.2, 1.8467),
        (INF, 0.706, None),
        (-23.541, 1.113, 1.8052),  # 5
        (-13.196, d6, None),
        (-10.806, 0.4, 1.6177),
        (9.219, 1.256, 1.8467),
        (52.946, d9, None),
        (9.977, 0.9, 1.5163),  # 10
        (11.321, 0.05, None),
        (6.284, 3.074, 1.4875),
        (-6.819, 0.32, 1.834),
        (-11015.044, 0.2, None),
        (7.549, 2.589, 1.4875),  # 15
        (-6.325, 0.175, None),
        (-390.475, 2.0, 1.834),
        (13.185, d18, None),
        (-6.148, 0.5, 1.804),
        (-21.695, d20, None),  # 20
        (INF, 0.6, 1.5163),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-18")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
