"""Zoom lens, 10 elements, 6.101 to 60.996 mm, f/2.88 to 4.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d23
    1: (0.8, 13.52229, 8.0, 3.61087, 8.52896, 0.496131),
    2: (1.61547, 11.61222, 6.11514, 5.31518, 9.01636, 0.495817),
    3: (22.1186, 1.99739, 1.47215, 14.98408, 5.52445, 0.494477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9310444, -3.423205e-05, -6.262213e-07, 1.482174e-08, 5.602027e-10),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (34.106, 1.3, 1.84666),  # 1
        (23.557, 4.6, 1.48749),
        (-220.945, 0.2, None),
        (20.967, 2.7, 1.48749),
        (51.636, d5, None),  # 5
        (48.316, 0.8, 1.834807),
        (6.121, 3.1, None),
        (-27.743, 0.7, 1.603112),
        (15.849, 0.5, None),
        (11.071, 1.6, 1.92286),  # 10
        (27.186, d11, None),
        (INF, d12, None),
        (8.694, 3.0, 1.583126),
        (-44.663, 2.07, None),
        (13.006, 0.7, 1.92286),  # 15
        (7.388, 1.2, None),
        (29.863, 2.0, 1.48749),
        (-37.089, 0.2, None),
        (INF, d19, None),
        (13.414, 2.0, 1.48749),  # 20
        (117.609, d21, None),
        (INF, 1.0, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7679836B2/example-1")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
