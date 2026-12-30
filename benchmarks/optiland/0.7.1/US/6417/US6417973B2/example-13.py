"""Zoom lens, 8 elements, 4.495 to 12.9 mm, f/2.608 to 4.489. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20
    1: (14.27434, 2.53628, 0.92173, 1.209979),
    2: (3.90534, 7.27318, 1.80916, 1.206578),
    3: (1.5, 14.59773, 1.00286, 1.209495),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00036379, 1.7551e-05, -1.2517e-06),
    11: (0.0, -0.0023148, -0.00010121, -1.9212e-05),
}  # fmt: skip


def rows(d6, d13, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (12.6404, 0.7, 1.8061),  # 1
        (5.3585, 1.8, None),
        (-1052.2383, 0.7, 1.834),
        (10.1978, 0.8, None),
        (9.5874, 1.8, 1.84666),  # 5
        (78.2817, d6, None),
        (INF, 1.2, None),
        (4.6302, 2.5, 1.8061),
        (45.0, 0.7, 1.84666),
        (4.604, 0.5, None),  # 10
        (9.9218, 2.0, 1.6935),
        (-10.0, 0.7, 1.834),
        (-165.7669, d13, None),
        (9.9392, 1.8, 1.60311),
        (-128.8622, d15, None),  # 15
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417973B2/example-13")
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
