"""Zoom lens, 9 elements, 4.8 to 23.06 mm, f/3.4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (14.79, 1.04, 3.72),
    2: (5.23, 7.19, 3.31),
    3: (0.6, 19.57, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000230462, -2.32974e-06, -4.19826e-10, 0.0),
    2: (-1.139, 0.000353617, 5.77702e-06, -2.02136e-07, 0.0),
    6: (0.0, 5.42425e-07, 3.28207e-05, 1.17839e-06, 0.0),
    8: (0.0, 0.000921096, 0.000124749, 5.68482e-06, 0.0),
    11: (0.0, 0.000571317, -0.00015456, 1.62938e-05, 0.0),
    13: (0.0, -0.000104005, 4.87637e-06, 8.2671e-07, -6.64788e-08),
    16: (0.0, 0.00015, -3e-06, 0.0, 0.0),
    17: (0.0, -0.000695258, -0.000167444, 4.54491e-06, 0.0),
    18: (0.0, -5.77585e-05, -0.000178396, 1.08789e-05, -2.68616e-07),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-35.337, 0.85, 1.85135),  # 1
        (6.306, 1.5, None),
        (10.904, 1.8, 2.5),
        (18.125, d4, None),
        (INF, 0.0, None),  # 5
        (5.116, 1.5, 1.85135),
        (11.394, 0.8, 1.902),
        (7.4, 0.3, None),
        (7.61, 1.07, 2.00069),
        (3.9, 1.8, 1.497),  # 10
        (-15.198, 0.5, None),
        (INF, d12, None),
        (-13.012, 0.8, 1.85),
        (32.137, 0.48, None),
        (12.977, 2.42, 1.8044),  # 15
        (-10.107, d16, None),
        (-7.0, 0.85, 1.497),
        (-21.162, 0.1, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8432623B2/example-8")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
