"""Zoom lens, 12 elements, 56.1 to 194 mm, f/3.77 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d22
    1: (2.69845, 20.72462, 38.6396),
    2: (35.06858, 1.41745, 60.88203),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    15: (0.0, -3.5e-09, -8.4282e-12, -7.5989e-14, -1.17e-15, 5.9223e-18),
}  # fmt: skip


def rows(d3, d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (47.76982, 1.4, 1.7552),  # 1
        (32.50521, 7.04573, 1.51633),
        (-271.1262, d3, None),
        (-157.80021, 2.96408, 1.84666),
        (-26.46083, 1.2, 1.6968),  # 5
        (64.36653, 2.18329, None),
        (-31.31715, 1.2, 1.7725),
        (205.51186, d8, None),
        (60.09702, 4.70821, 1.497),
        (-45.92341, 0.8, None),  # 10
        (INF, 1.0, None),
        (79.82689, 5.8175, 1.603001),
        (-23.88946, 1.2, 1.80384),
        (135.0, 0.0, 10001.0),
        (135.0, 0.1, None),  # 15
        (20.1732, 4.36498, 1.603001),
        (74.08164, 11.31532, None),
        (24.5228, 2.30769, 1.804109),
        (11.12758, 5.4574, 1.60342),
        (-36.77551, 1.76134, None),  # 20
        (-16.78364, 2.0, 1.748099),
        (92.83962, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123422B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
print(json.dumps(out))
