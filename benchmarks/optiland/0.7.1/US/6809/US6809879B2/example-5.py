"""Zoom lens, 7 elements, 4.52515 to 12.89196 mm, f/2.6711 to 4.4763. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.92228, 2.53628, 0.92173),
    2: (4.23438, 7.22848, 1.27616),
    3: (1.5, 12.85864, 0.95077),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00066041, 3.9242e-06, -1.7226e-06),
    6: (0.0, -0.0010437, -6.3082e-06, -9.2395e-06),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (64.1337, 0.7, 1.7432),  # 1
        (5.0405, 2.0, None),
        (7.8601, 1.8, 1.84666),
        (12.3412, d4, None),
        (INF, 1.2, None),  # 5
        (3.6368, 2.0, 1.7432),
        (10.0, 0.7, 1.76182),
        (2.9808, 0.4, None),
        (9.0622, 0.7, 1.59551),
        (5.0, 1.3, 1.7725),  # 10
        (-141.3919, d11, None),
        (17.3027, 1.8, 1.48749),
        (-16.4797, d13, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2111, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809879B2/example-5")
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
