"""Zoom lens, 13 elements, 3.605 to 101.914 mm, f/1.39 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.18  # no value depends on it

POSITIONS = {  # d7, d14, d20, d23
    1: (0.65, 28.16, 7.719, 5.371),
    2: (23.028, 5.782, 3.093, 9.998),
    3: (26.956, 1.855, 11.795, 1.296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -9.45e-05, -1.93e-07, -6.11e-09, -4.4e-12),
    21: (0.0, -8.93e-05, -2.22e-06, 1.72e-07, -3.74e-09),
}  # fmt: skip


def rows(d7, d14, d20, d23):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (102.782, 1.4, 1.8),  # 1
        (35.245, 7.21, 1.497),
        (-699.798, 0.2, None),
        (37.959, 4.74, 1.497),
        (295.265, 0.15, None),  # 5
        (29.581, 3.43, 1.6968),
        (75.598, d7, None),
        (56.892, 0.8, 1.883),
        (6.049, 3.554, None),
        (-15.022, 0.6, 1.883),  # 10
        (32.341, 0.15, None),
        (15.789, 3.4, 1.84666),
        (-15.789, 0.6, 1.7725),
        (656.588, d14, None),
        (INF, 0.35, None),  # 15
        (10.655, 3.94, 1.68997),
        (-531.095, 0.255, None),
        (12.414, 2.13, 1.58913),
        (32.968, 0.88, 1.8),
        (7.507, d20, None),  # 20
        (11.243, 4.05, 1.58913),
        (-8.233, 0.65, 1.84666),
        (-14.994, d23, None),
        (INF, 2.41, 1.51633),
        (INF, 2.2, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9557541B2/embodiment-1")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
