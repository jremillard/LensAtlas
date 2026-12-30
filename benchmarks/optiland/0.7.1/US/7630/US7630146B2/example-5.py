"""Zoom lens, 6 elements, 6.8 to 19.6 mm, f/4.06 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d10
    1: (20.75, 9.44),
    2: (5.93, 13.5),
    3: (1.59, 16.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000711373, -8.0619e-06, 8.20716e-08, -5.91372e-10),
    2: (1.699, -0.000100477, -3.22516e-06, 1.27304e-08, -6.8492e-10),
    3: (0.0, 0.000452048, 0.0, 0.0, 0.0),
    5: (0.0, -0.00087121, -0.00020352, 3.9875e-05, -3.56969e-06),
    7: (0.0, -0.0043434, -0.0020031, 0.000509009, -8.25084e-05),
    10: (0.0, -0.000499676, 8.47866e-05, -2.01824e-05, 0.0),
}  # fmt: skip


def rows(d3, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-14.031, 0.5, 1.497),  # 1
        (11.216, 1.15, 1.84666),
        (17.084, d3, None),
        (INF, -0.04, None),
        (4.769, 1.6, 1.72916),  # 5
        (7.779, 1.2, 1.497),
        (2.631, 0.5, None),
        (5.876, 1.75, 1.72916),
        (-7.129, 1.35, 1.94595),
        (-17.837, d10, None),  # 10
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630146B2/example-5")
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
print(json.dumps(out))
