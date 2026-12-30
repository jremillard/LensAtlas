"""Zoom lens, 12 elements, 4.79 to 94.49 mm, f/1.65 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23
    1: (0.67, 25.24, 7.51, 6.84),
    2: (20.22, 5.7, 2.66, 11.69),
    3: (24.51, 1.4, 12.94, 1.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.950879, 0.000122186, 1.18292e-06, -1.8537e-09, 3.29077e-10),
    19: (36.2611, -0.000300814, -1.55891e-06, -6.72189e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (56.792, 1.6, 1.84666),  # 1
        (25.828, 7.13, 1.60311),
        (-899.45, 0.2, None),
        (25.404, 3.62, 1.804),
        (75.745, d5, None),  # 5
        (64.274, 0.7, 1.883),
        (6.355, 1.87, None),
        (17.714, 0.6, 1.7725),
        (11.146, 1.7, None),
        (-25.447, 0.6, 1.7725),  # 10
        (30.421, 0.3, None),
        (13.847, 1.66, 1.94595),
        (78.491, d13, None),
        (INF, 1.3, None),
        (10.133, 3.36, 1.58313),  # 15
        (86.836, 2.44, None),
        (-74.636, 0.65, 1.84666),
        (36.631, 0.58, None),
        (57.105, 1.56, 1.58313),
        (-42.525, d20, None),  # 20
        (17.183, 3.58, 1.51633),
        (-9.574, 0.6, 1.84666),
        (-15.67, d23, None),
        (INF, 2.25, 1.51633),
        (INF, 4.02, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248707B2/example-4")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
