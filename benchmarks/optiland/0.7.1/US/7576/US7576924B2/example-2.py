"""Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.71 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12
    1: (12.17, 1.3),
    2: (4.33, 5.48),
    3: (0.49, 13.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000681162, 2.01536e-05, -2.08991e-06, 4.58655e-08),
    6: (-0.456, -1.96453e-05, 1.9611e-05, 2.34309e-07, 0.0),
    10: (0.0, 0.00106482, 3.13255e-05, -2.41829e-06, 2.00493e-07),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-23.483, 0.7, 1.883),  # 1
        (6.256, 1.46, None),
        (12.278, 1.52, 1.84666),
        (-353.569, d4, None),
        (INF, 0.0, None),  # 5
        (5.791, 2.4, 1.61772),
        (-10.057, 0.5, 2.00069),
        (29.274, 0.25, None),
        (8.54, 2.15, 1.51742),
        (-12.235, 5.99, None),  # 10
        (-3.567, 1.0, 1.618),
        (-6.673, d12, None),
        (INF, 0.84, 1.53996),
        (INF, 0.26, None),
        (INF, 0.49, 1.51633),  # 15
        (INF, 0.58, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576924B2/example-2")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
