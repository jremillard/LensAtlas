"""Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.35  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (1.2, 18.23131, 5.3088, 2.62271, 0.617242),
    2: (7.20901, 9.11522, 6.707, 4.12271, 0.600336),
    3: (11.92124, 2.01663, 15.07343, 3.12271, 0.583684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.5841, 0.0015753, -2.5713e-05, 7.658e-07, -6.4884e-09),
    11: (-0.477, -0.00022096, 8.476e-06, -1.7075e-06, 1.1473e-07),
    17: (2.7055, -0.00048396, -2.1917e-05, 1.0346e-06, -6.3119e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (18.5517, 0.9, 1.945944),  # 1
        (15.2389, 3.3, 1.64),
        (173.1, d3, None),
        (112.314, 1.0, 1.8061),
        (6.5795, 2.8, None),  # 5
        (-33.4717, 0.7, 1.754998),
        (22.3997, 0.2, None),
        (12.401, 1.9, 1.808095),
        (171.6781, d9, None),
        (INF, 1.5, None),  # 10
        (9.5483, 1.7, 1.58913),
        (-17.895, 0.2, None),
        (6.396, 2.7, 1.49782),
        (31.641, 1.1, 1.795041),
        (4.633, 1.0, None),  # 15
        (INF, d16, None),
        (9.5068, 1.7, 1.51633),
        (38.0774, d18, None),
        (INF, 0.553, 1.54437),
        (INF, 0.513, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390937B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
