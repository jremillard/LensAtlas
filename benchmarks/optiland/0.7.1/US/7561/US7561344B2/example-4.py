"""Zoom lens, 8 elements, 6.78 to 32.36 mm, f/3.28 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14, d16
    1: (1.8, 15.15, 5.19, 1.45, 2.809881),
    2: (4.99, 5.81, 9.2, 2.84, 2.815671),
    3: (15.16, 1.41, 15.64, 1.08, 2.818288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000248921, -1.97347e-06, 0.0, 0.0),
    5: (-2.86375, 0.00185358, -2.41558e-05, 8.96295e-07, -1.58748e-08),
    8: (-2.3366, 0.000130026, 1.26205e-05, -1.57731e-06, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (24.751, 0.9, 1.84666),  # 1
        (15.33, 3.3, 1.772499),
        (135.311, d3, None),
        (-57.014, 1.3, 1.86153),
        (5.643, 2.16, None),  # 5
        (9.619, 1.7, 1.92286),
        (20.484, d7, None),
        (7.587, 2.2, 1.51948),
        (-15.058, 0.32, None),
        (6.462, 1.6, 1.772499),  # 10
        (15.488, 1.1, 1.84666),
        (4.018, d12, None),
        (9.638, 2.1, 1.48749),
        (-225.919, d14, None),
        (INF, 0.3, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7561344B2/example-4")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
