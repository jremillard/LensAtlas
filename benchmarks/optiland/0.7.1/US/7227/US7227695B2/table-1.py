"""Zoom lens, 6 elements, 4.40 to 13.00 mm, f/3.6 to 6.3. Optiland 0.7.1.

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
    1: (8.6, 3.25, 1.17053),
    2: (3.34, 5.57, 1.173237),
    3: (0.34, 9.48, 1.175007),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00037957, 7.287e-05, -5.9022e-06),
    4: (0.0, -0.0011275, 5.576e-05, -8.8593e-06),
    6: (0.0, -0.00025165, -6.8257e-05, 0.0),
    9: (0.0, 0.010802, 0.0015863, 2e-05),
    10: (0.0, -0.0053057, 0.00073506, 4.4593e-06),
    11: (0.0, -0.0028029, 0.0003843, 2.5e-05),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (371.737, 0.5, 1.883),  # 1
        (4.285, 0.93, None),
        (7.896, 1.0, 1.84666),
        (36.355, d4, None),
        (INF, 0.2, None),  # 5
        (3.577, 1.17, 1.87408),
        (250.0, 1.0, 1.69287),
        (1.899, 1.55, 1.58636),
        (6.428, d9, None),
        (-6.904, 0.9, 1.65128),  # 10
        (-4.562, 1.0, None),
        (INF, 0.5, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227695B2/table-1")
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
