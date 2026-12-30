"""Zoom lens, 6 elements, 4.40 to 13.00 mm, f/3.5 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (7.95, 2.99, 1.266649),
    2: (3.18, 5.31, 1.267138),
    3: (0.46, 9.22, 1.265715),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -6.3085e-05, -8.5225e-06, 0.0),
    3: (0.0, -0.00077823, 6.2326e-05, -1.2357e-05),
    4: (0.0, -0.0016913, 2.1552e-05, -1.6513e-05),
    6: (0.0, -0.00038972, -8.9671e-05, 0.0),
    9: (0.0, 0.010781, 0.0016503, 2e-05),
    10: (0.0, -0.0075191, 0.00066822, 4.4593e-06),
    11: (0.0, -0.0042498, 0.00024916, 2.5e-05),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (20.838, 0.5, 1.883),  # 1
        (3.633, 1.01, None),
        (5.937, 0.96, 1.84666),
        (11.973, d4, None),
        (INF, 0.2, None),  # 5
        (3.548, 1.16, 1.83481),
        (125.0, 1.0, 1.6874),
        (1.999, 1.8, 1.59884),
        (7.987, d9, None),
        (-5.409, 0.9, 1.63854),  # 10
        (-4.1, 1.0, None),
        (INF, 0.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227695B2/embodiment-2")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
print(json.dumps(out))
